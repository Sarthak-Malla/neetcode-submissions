class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        t = temperatures
        n = len(t)
        if n == 1:
            return [0]

        result = [0] * n
        curr_max_idx = n - 1
        st = []

        for i in range(n - 1, -1, -1):
            if not st:
                st.append((i, t[i]))
                curr_max_idx = i
                continue
            
            while st and t[i] >= st[-1][1]:
                st.pop()
            
            if st:
                curr_max_idx, _ = st[-1]
                result[i] = curr_max_idx - i

            st.append((i, t[i]))
            curr_max_idx = i
            
        return result
