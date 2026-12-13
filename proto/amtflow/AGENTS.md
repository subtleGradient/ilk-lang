# Tensor-sample evidence

Follow [Tom’s rules](../../AGENTS.md) every session: derive physics from Binyamin’s continuum mechanics through asymmetric tensor samples, never the reverse, with zero fudge factors and explicit relativistic treatment for any physical claim.

- Only tensor samples are medium state. The run recipe and boundary inputs go in a separate run record ([amt_record.py](shatter/amt_record.py)). Read everything else out of the samples ([amt_frame_load.py](shatter/amt_frame_load.py)).
- Keep synthetic noise, numerical checks and physical results apart, and label each one for what it is.
- When a step can’t continue, stop and record why. Don’t patch the state to get past it.
- Add a check beside any new update, and list it under [Validation](../../AGENTS.md#validation).
- Archived work from this folder is listed in the [tombstones](../../TOMBSTONES.md).
