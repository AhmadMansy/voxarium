// SPDX-License-Identifier: AGPL-3.0-or-later
const fs = require('node:fs');
const path = require('node:path');

let cached = null;

function loadManifests() {
  if (cached) return cached;
  const file = path.join(__dirname, 'manifests.json');
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!parsed || !Array.isArray(parsed.models)) throw new Error('manifests.json is malformed');
  const byId = new Map(parsed.models.map((model) => [model.id, model]));
  if (!byId.has(parsed.defaultModelId)) throw new Error('manifests.json has no default model');
  cached = {
    document: parsed,
    models: parsed.models,
    byId,
    defaultModelId: parsed.defaultModelId,
  };
  return cached;
}

function getModel(id) {
  const { byId, defaultModelId } = loadManifests();
  return byId.get(id) || byId.get(defaultModelId);
}

function modelDir(dirs, id) {
  return path.join(dirs.models, id);
}

function stagingDir(dirs, id) {
  return path.join(dirs.models, '.staging', id);
}

/** Files needed to run a model at a chosen precision. */
function filesFor(id, quality) {
  const model = getModel(id);
  return model.files.filter((file) => file.required || !quality || file.quality === quality);
}

function hasPinnedFiles(id) {
  const model = getModel(id);
  return model.files.length > 0 && model.files.every((file) => /^[a-f0-9]{64}$/i.test(file.sha256 || ''));
}

/** FNV-1a (32-bit) as 8 hex digits. Mirrors src/models/license.ts. */
function fnv1a(text) {
  let hash = 0x811c9dc5;
  for (let index = 0; index < text.length; index += 1) {
    hash ^= text.charCodeAt(index);
    hash = Math.imul(hash, 0x01000193) >>> 0;
  }
  return hash.toString(16).padStart(8, '0');
}

/**
 * What a license acknowledgment is recorded against: the id, plus a hash of the
 * conditions when there are any. Mirrors licenseAckKey in src/models/license.ts.
 */
function licenseAckKey(license) {
  if (!license) return '';
  const conditions = license.conditions || {};
  const keys = Object.keys(conditions).filter((key) => {
    const value = conditions[key];
    return value !== undefined && value !== null && value !== false && value !== '';
  });
  if (!keys.length) return license.id;
  const canonical = JSON.stringify(keys.sort().map((key) => [key, conditions[key]]));
  return `${license.id}+${fnv1a(canonical)}`;
}

function isConditional(license) {
  const c = (license && license.conditions) || {};
  return Boolean(c.revenueCapUsd || c.noHostedService || c.attribution || c.baseModelLicense || c.outputsRestricted || c.inheritedFrom);
}

/** Same rule as src/models/license.ts: these models need an acknowledgment before install and use. */
function requiresLicenseAck(model) {
  const license = model.license || {};
  return Boolean(license.restricted || license.review || license.commercial === false || isConditional(license));
}

module.exports = {
  licenseAckKey,
  isConditional,
  requiresLicenseAck,
  loadManifests,
  getModel,
  modelDir,
  stagingDir,
  filesFor,
  hasPinnedFiles,
};
