with open("twincle.txt") as f:
    content=f.read()
    if("twinkle" in content):
        print("present in content ...")
    else:
        print("not present in content ...")