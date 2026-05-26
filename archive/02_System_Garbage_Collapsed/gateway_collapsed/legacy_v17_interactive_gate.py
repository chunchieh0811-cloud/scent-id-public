import os

def classify(path):

    p = path.lower()

    if "cloud" in p:
        return "雲端"

    if "block" in p:
        return "拒絕"

    return "本機"

def main():

    print("================================")
    print("        SID 閘門系統")
    print("================================")

    path = input("請輸入檔案或指令：\n> ")

    route = classify(path)

    print("\n==============================")
    print(f"📍 分類結果：{route}")
    print("==============================")

    if route == "本機":

        print("")
        print("請選擇操作：")
        print("1️⃣ 允許進入")
        print("2️⃣ 拒絕執行")
        print("3️⃣ 進入修復")

        choice = input("\n請輸入 1 / 2 / 3：\n> ")

        if choice == "1":
            print("\n✅ 已允許")

        elif choice == "2":
            print("\n🛑 已拒絕")

        elif choice == "3":
            print("\n🧠 已進入修復模式")

        else:
            print("\n⚠️ 無效輸入，系統已阻擋")

    elif route == "雲端":

        print("\n☁️ 已分流至雲端")

    else:

        print("\n🚫 已阻擋")

    print("\n================================")
    print("        SID 閘門結束")
    print("================================")

if __name__ == "__main__":
    main()
