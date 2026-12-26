class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            result += f"{len(string)}#{string}"
        return result

    def decode(self, s: str) -> List[str]:
        result = []

        while s != "":
            marker_index = s.find('#')
            read_count = int(s[0:marker_index])
            s = s[marker_index + 1:]
            temp = ""
            for i in range(0,read_count):
                temp += s[0]
                s = s[1:]
            result.append(temp)
            temp = ""

        return result

        



if __name__ == "__main__":
    # sample = ["we","say",":","yes","!@#$%^&*()"]
    a = Solution()
    # b = a.encode(sample)
    # print(b)
    b = '10#!@#$%^&*()'
    c = a.decode(b)
    print(c)
