from Tester import Tester


class Solution:
    def simplifyPath(self, path: str) -> str:
        segs = []  # Container for final path segments

        # Split string at / so we get list of strings without /
        raw_segs = path.split("/")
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
