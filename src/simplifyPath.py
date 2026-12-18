from Tester import Tester


class Solution:
    def simplifyPath(self, path: str) -> str:
        raw_segs = path.split("/")
        segs = []
        for seg in raw_segs:
            match seg:
                case "." | "":
                    continue
                case "..":
                    if segs:
                        segs.pop()
                case _:
                    segs.append(seg)

        return "/" + "/".join(segs)


if __name__ == "__main__":
    t = Tester()
    path = "/home/"
    path = "/home//foo/"
    path = "/home/user/Documents/../Pictures"
    path = "/../"
    path = "/.../a/../b/c/../d/./"
