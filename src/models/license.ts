// SPDX-License-Identifier: AGPL-3.0-or-later
import type { LicenseAck, LicenseConditions, ModelLicense, ModelManifest } from './types';

export interface LicenseBadge {
  label: string;
  tone: 'ok' | 'warn' | 'danger' | 'muted';
  title: string;
}

const usd = (value: number) => `USD ${value.toLocaleString('en-US')}`;

/** True when the license carries terms beyond a plain commercial yes/no. */
export function isConditional(license: ModelLicense): boolean {
  return licenseConditions(license).length > 0;
}

/** Each condition of a license in plain words, in a fixed order. */
export function licenseConditions(license: ModelLicense): string[] {
  const c: LicenseConditions = license.conditions || {};
  const items: string[] = [];
  if (c.revenueCapUsd) items.push(`Commercial use only while your annual revenue is under ${usd(c.revenueCapUsd)}.`);
  if (c.noHostedService) items.push('You may not offer the model to others as a hosted service or API.');
  if (c.attribution) items.push(`Published audio must carry this credit: "${c.attribution}".`);
  if (c.baseModelLicense) items.push(`The ${c.baseModelLicense} also applies.`);
  if (c.outputsRestricted) items.push('The generated audio itself has usage restrictions; read the license before publishing it.');
  if (c.inheritedFrom) items.push(`Inherits the terms of ${c.inheritedFrom}.`);
  return items;
}

/** The credit to show next to a take, if the license asks for one. */
export function licenseAttribution(license: ModelLicense): string | null {
  return license.conditions?.attribution?.trim() || null;
}

/** FNV-1a (32-bit) of a string, as 8 hex digits. Mirrored in electron/models/registry.cjs. */
function fnv1a(text: string): string {
  let hash = 0x811c9dc5;
  for (let index = 0; index < text.length; index += 1) {
    hash ^= text.charCodeAt(index);
    hash = Math.imul(hash, 0x01000193) >>> 0;
  }
  return hash.toString(16).padStart(8, '0');
}

/**
 * What an acknowledgment is recorded against: the license id, plus a hash of the
 * conditions when there are any, so a change in the terms asks the user again.
 * Mirrored in electron/models/registry.cjs.
 */
export function licenseAckKey(license: ModelLicense): string {
  const conditions = license.conditions || {};
  const keys = Object.keys(conditions).filter((key) => {
    const value = conditions[key as keyof LicenseConditions];
    return value !== undefined && value !== null && value !== false && value !== '';
  });
  if (!keys.length) return license.id;
  const canonical = JSON.stringify(keys.sort().map((key) => [key, conditions[key as keyof LicenseConditions]]));
  return `${license.id}+${fnv1a(canonical)}`;
}

export function licenseBadge(license: ModelLicense): LicenseBadge {
  if (license.review) {
    return {
      label: `${license.id} · review`,
      tone: 'danger',
      title: `${license.name} needs legal review before commercial use.`,
    };
  }
  if (isConditional(license)) {
    return {
      label: `${license.id} · conditional`,
      tone: 'warn',
      title: `${license.name}: ${licenseConditions(license).join(' ')}`,
    };
  }
  if (license.restricted) {
    return {
      label: license.id,
      tone: 'warn',
      title: `${license.name} has conditions. Read and acknowledge before installing.`,
    };
  }
  if (license.commercial === false) {
    return {
      label: `${license.id} · non-commercial`,
      tone: 'warn',
      title: `${license.name} does not allow commercial use as published.`,
    };
  }
  if (license.commercial == null) {
    return { label: license.id, tone: 'muted', title: `${license.name} · terms need review.` };
  }
  return { label: license.id, tone: 'ok', title: `${license.name} allows commercial use.` };
}

export function requiresLicenseAck(model: ModelManifest): boolean {
  return Boolean(model.license.restricted || model.license.review || model.license.commercial === false || isConditional(model.license));
}

export function licenseAcknowledged(model: ModelManifest, acks: Record<string, LicenseAck> | null | undefined): boolean {
  if (!requiresLicenseAck(model)) return true;
  const ack = acks?.[model.id];
  return Boolean(ack && ack.licenseId === licenseAckKey(model.license));
}

export function licenseSummary(model: ModelManifest, { conditions: listConditions = true }: { conditions?: boolean } = {}): string {
  const commercial =
    model.license.commercial === true
      ? 'Commercial use allowed.'
      : model.license.commercial === false
        ? 'Non-commercial only.'
        : 'Commercial terms need review.';
  const commercialText = isConditional(model.license) && model.license.commercial === true ? listConditions ? 'Commercial use allowed, with conditions:' : 'Commercial use allowed, with conditions.' : commercial;
  const conditions = listConditions ? licenseConditions(model.license) : [];
  const extra = model.license.watermark ? ' Outputs are watermarked.' : '';
  return `${model.license.name}. ${commercialText}${conditions.length ? ` ${conditions.join(' ')}` : ''}${extra}`;
}

export function canInstallModel(
  model: ModelManifest,
  acks: Record<string, LicenseAck> | null | undefined,
  readiness?: { ready: boolean; available?: boolean; reason?: string | null } | null,
): { ok: boolean; reason?: string } {
  const runtimeReady = readiness ? readiness.ready : model.runtimePack.available;
  // A runtime that can be downloaded or built is installed together with the model.
  const runtimeInstallable = Boolean(readiness?.available);
  if (!runtimeReady && !runtimeInstallable) {
    return {
      ok: false,
      reason:
        readiness?.reason ||
        model.runtimePack.reason ||
        'The runtime pack for this model is not installed.',
    };
  }
  if (!model.files.length) {
    return { ok: false, reason: 'No verified files are pinned for this model yet.' };
  }
  if (!licenseAcknowledged(model, acks)) {
    return { ok: false, reason: `Acknowledge the ${model.license.name} before installing.` };
  }
  return { ok: true };
}
