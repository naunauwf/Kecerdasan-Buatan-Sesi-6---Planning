import time

class VisualBlockWorld:
    def __init__(self):
        self.on = {
            "B": "A",
            "C": "D",
            "E": "C",
            "F": "G",
            "H": "J"
        }

        self.ontable = {"A", "D", "G", "I", "J"}
        self.holding = None

    def display(self, step=""):
        print("\n========================")
        print("STEP:", step)
        print("GRIPPER:", self.holding if self.holding else "[kosong]")

        # bangun stack
        stacks = []
        for base in self.ontable:
            stack = [base]
            while True:
                found = None
                for k in self.on:
                    if self.on[k] == stack[-1]:
                        found = k
                        break
                if found:
                    stack.append(found)
                else:
                    break
            stacks.append(stack)

        print("BLOCKS:")
        for s in stacks:
            print(" -> ".join(s))

        print("========================")
        time.sleep(0.5)

    # OPERATORS
    def UNSTACK(self, x, y):
        self.display(f"UNSTACK({x},{y})")
        del self.on[x]
        self.holding = x

    def STACK(self, x, y):
        self.display(f"STACK({x},{y})")
        self.on[x] = y
        self.holding = None

    def PICKUP(self, x):
        self.display(f"PICKUP({x})")
        self.ontable.remove(x)
        self.holding = x

    def PUTDOWN(self, x):
        self.display(f"PUTDOWN({x})")
        self.ontable.add(x)
        self.holding = None

    def solve(self):
        print("=== MULAIIIIIIIIIIIIIIIIIIIII ===")
        self.display("INITIAL")

        self.UNSTACK("B","A")
        self.PUTDOWN("B")

        self.UNSTACK("E","C")
        self.PUTDOWN("E")

        self.UNSTACK("C","D")
        self.PUTDOWN("C")

        self.PICKUP("C")
        self.STACK("C","B")

        self.UNSTACK("F","G")
        self.PUTDOWN("F")

        self.PICKUP("G")
        self.STACK("G","F")

        self.UNSTACK("H","J")
        self.PUTDOWN("H")

        self.PICKUP("I")
        self.STACK("I","H")

        self.PICKUP("J")
        self.STACK("J","I")

        print("\n=== SELESAIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII ===")


# RUN (INI WAJIB ADA!)
bw = VisualBlockWorld()
bw.solve()