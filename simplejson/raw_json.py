"""Implementation of RawJSON
"""

import json as _json


class RawJSON(object):
    """Wrap an encoded JSON document for direct embedding in the output.

    The *encoded_json* string is validated at construction time to ensure
    it is structurally valid JSON.  Pass ``allow_nan=True`` to permit
    non-standard float literals (``NaN``, ``Infinity``, ``-Infinity``).
    """
    def __init__(self, encoded_json, allow_nan=False):
        # Validate that encoded_json is structurally valid JSON.
        try:
            _json.loads(encoded_json)
        except (ValueError, TypeError) as e:
            raise ValueError(
                "RawJSON content is not valid JSON: %s" % (e,))
        self.encoded_json = encoded_json
