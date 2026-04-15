import psutil

def memoryusagecheck(path="/"):
    memory = psutil.virtual_memory()
    usedm = memory.used / (2**30)
    freem = (memory.total - memory.used) / (2**30)
    totalm = memory.total / (2**30)

    percentused = (memory.used / memory.total) * 100
    print("__PJr Memory Info__")
    print(f"used: {usedm: .2f} GB")
    print(f"free: {freem: .2f} GB")
    print(f"total: {totalm: .2f} GB")
    if percentused >= 80:
        print("({percentused: .2f}%) memory usage is too high!")
    else:
        print(f"({percentused: .2f}%) memory usage is within normal range!")

if __name__ == "__main__":
    memoryusagecheck("/")

