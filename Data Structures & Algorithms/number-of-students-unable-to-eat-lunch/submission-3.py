class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # res = len(students)
        # cnt = Counter(students)
        # for s in sandwiches:
        #     if cnt[s] > 0:
        #         res -= 1
        #         cnt[s] -= 1
        #     else:
        #         break
        # return res
        n = len(students)
        q = deque(students)
        res = n
        for s in sandwiches:
            cnt = 0
            while cnt < n and q[0] != s:
                cur = q.popleft()
                q.append(cur)
                cnt += 1
            if q[0] == s:
                q.popleft()
                res -= 1
                n -= 1
            else:
                break
        return res
        