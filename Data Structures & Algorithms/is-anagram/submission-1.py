class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        Get the frequence map and then compare the dict
        """
        s_freq_map = self._get_frequence_map(s)
        t_freq_map = self._get_frequence_map(t)
        return s_freq_map == t_freq_map

    
    def _get_frequence_map(self, s: str) -> Dict(str, int):
        """
        given a string, provide the frequency map
        eg racecar
        {
            r: 2,
            a: 2,
            c: 2,
            e: 1
        }
        """
        freq_map = {}
        for c in s:
            if c in freq_map:
                freq_map[c] += 1
            else:
                freq_map[c] = 1
        return freq_map
        