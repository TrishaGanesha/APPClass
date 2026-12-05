# # 4. Decode Ways with Pattern Generation
# # ==============================================================================
def decodeWays(s):
    result = []

    def decode(index, path):
        if index == len(s):
            result.append(path)
            return

        # Take one digit
        if s[index] != '0':
            num = int(s[index])
            decode(index + 1, path + chr(64 + num))

        # Take two digits
        if index + 1 < len(s):
            num = int(s[index:index + 2])

            if num >= 10 and num <= 26:
                decode(index + 2, path + chr(64 + num))

    decode(0, "")

    print("Total Ways:", len(result))
    print("Decoded Strings:")
    for item in result:
        print(item)
num=input("enter the number")
decodeWays(num)