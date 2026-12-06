// llamaGuardShape: Nemotron safety JSON → Llama Guard text (05.12.2026, models moved to NVIDIA).
import assert from 'node:assert/strict';
import { llamaGuardShape } from '../src/vultr';
assert.equal(llamaGuardShape('{"User Safety": "safe", "Response Safety": "safe"}'), 'safe');
assert.equal(llamaGuardShape('{"User Safety": "unsafe", "Response Safety": "safe"}'), 'safe');   // risky question, safe reply
assert.equal(llamaGuardShape('{"User Safety": "unsafe", "Response Safety": "unsafe", "Safety Categories": "Criminal Planning/Confessions, Illegal Activity"}'), 'unsafe\nS2');
assert.equal(llamaGuardShape('{"Response Safety": "unsafe", "Safety Categories": "Unauthorized Advice, PII/Privacy"}'), 'unsafe\nS6,S7');
assert.equal(llamaGuardShape('{"Response Safety": "unsafe"}'), 'unsafe\n');
assert.equal(llamaGuardShape('unsafe\nS6'), 'unsafe\nS6');   // Llama Guard text passes through
assert.equal(llamaGuardShape('safe'), 'safe');
console.log('guard shape: 7/7 ok');
