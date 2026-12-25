// Gerätestufe, einmal beim Start festgelegt und während der Fahrt nie gewechselt (ein Wechsel hiesse: alle Shader neu übersetzen).
// 0 = leicht (Handy, eingebaute Grafik in Notebooks), 1 = mittel, 2 = hoch. Mit ?q=0..2 fest wählbar.
const qs = new URLSearchParams(location.search);
export const phone = matchMedia('(pointer:coarse)').matches;
const name = await (async () => { try { if (!qs.has('gl') && navigator.gpu) { const a = await navigator.gpu.requestAdapter({ powerPreference: 'high-performance' }), i = a?.info; if (i) return `${i.vendor} ${i.architecture} ${i.description}`.toLowerCase(); } } catch (e) { } try { const g = document.createElement('canvas').getContext('webgl'), x = g.getExtension('WEBGL_debug_renderer_info'), n = String(g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER)).toLowerCase(); g.getExtension('WEBGL_lose_context')?.loseContext(); return n; } catch (e) { return ''; } })();
const alt = (() => { try { return JSON.parse(localStorage.getItem('rhycity-stufe')); } catch (e) { return null; } })();      // beim letzten Besuch gemessen
export const STUFE = qs.has('q') ? Math.max(0, Math.min(2, +qs.get('q'))) : alt ?? (phone ? 0 : /nvidia|geforce|rtx|radeon rx|\brdna|apple/.test(name) && !/intel/.test(name) ? 1 : 0), LEICHT = STUFE === 0, GPU = name;
export const merkeStufe = s => { try { localStorage.setItem('rhycity-stufe', s); } catch (e) { } };
