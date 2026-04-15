import shutil
import pathlib

def diskusagecheck(path="/"):
    total, used, free = shutil.disk_usage(path)

    totalingb = total / (2**30)
    freeingb = free / (2**30)
    usedingb = used / (2**30)

    percentused = (used / total) * 100

    print(f"disk usage for: {path}")
    print(f"Total: {totalingb: .2f} GB")
    print(f"used: {usedingb: .2f} GB. percentage_use: ({percentused: .1f}%)")
    print(f"free: {freeingb: .2f} GB")

    if percentused >= 80:
        print("({percentused}%) disk usage is high, free up space!")
    else:
        print(f"({percentused}%) disk usage is within normal range!")

if __name__ == "__main__":
    diskusagecheck("/")
    
