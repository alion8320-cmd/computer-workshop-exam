# سوال دوم - فایل لیست خرید

try:
    items = ["شیر\n", "نان\n", "تخم مرغ\n", "برنج\n", "روغن\n"]

    f = open(r"C:\Users\alieh\Desktop\exam\shopping.txt", "w", encoding="utf-8")
    f.writelines(items)
    f.close()

    f = open(r"C:\Users\alieh\Desktop\exam\shopping.txt", "r", encoding="utf-8")
    content = f.read()
    f.close()

    print(content)

    if "شیر" in content:
        print("Milk is in the shopping list")
    else:
        print("Milk is not in the shopping list")

except:
    print("Error in file")
