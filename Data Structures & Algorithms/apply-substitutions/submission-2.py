import re
class Solution:
    def applySubstitutions(self, replacements: List[List[str]], text: str) -> str:
        mapping = {k: v for k, v in replacements}
        cache = {}
        visit = set()

        def resolve(key):
            if key in cache:
                return cache[key]
            
            if key in visit:
                raise ValueError("cycle detected")
            if key not in mapping:
                raise ValueError("unknown variable")

            visit.add(key)

            value = re.sub(
                r"%(\w+)%",
                lambda match: resolve(match.group(1)),
                mapping[key]
            )

            visit.remove(key)
            cache[key] = value
            return value
        
        return re.sub(
            r"%(\w+)%",
            lambda match: resolve(match.group(1)),
            text
        )
