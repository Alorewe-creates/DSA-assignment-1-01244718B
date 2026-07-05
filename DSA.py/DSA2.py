# -----------------------------
# Support Ticket Node
# -----------------------------
class SupportTicket:
    def __init__(self, tid, name, problem):
        self.tid = tid
        self.name = name
        self.problem = problem
        self.link = None


# -----------------------------
# Queue Class
# -----------------------------
class SupportQueue:
    def __init__(self):
        self.start = None

    # Add ticket to end
    def add_ticket(self, tid, name, problem):
        node = SupportTicket(tid, name, problem)

        if not self.start:
            self.start = node
            return

        temp = self.start
        while temp.link:
            temp = temp.link
        temp.link = node

    # Insert after a specific ticket
    def urgent_ticket(self, target, tid, name, problem):
        temp = self.start

        while temp:
            if temp.tid == target:
                node = SupportTicket(tid, name, problem)
                node.link = temp.link
                temp.link = node
                return
            temp = temp.link

        print("Target ticket not found.")

    # Remove ticket
    def remove_ticket(self, tid):
        if not self.start:
            return

        if self.start.tid == tid:
            self.start = self.start.link
            return

        prev = self.start
        curr = self.start.link

        while curr:
            if curr.tid == tid:
                prev.link = curr.link
                return
            prev = curr
            curr = curr.link

        print("Ticket not found.")

    # Find middle ticket
    def middle_ticket(self):
        if not self.start:
            return None

        slow = self.start
        fast = self.start

        while fast and fast.link:
            slow = slow.link
            fast = fast.link.link

        return slow

    # Reverse queue
    def reverse(self):
        prev = None
        curr = self.start

        while curr:
            nxt = curr.link
            curr.link = prev
            prev = curr
            curr = nxt

        self.start = prev

    # Display queue
    def show(self):
        if not self.start:
            print("Queue is empty.")
            return

        temp = self.start
        while temp:
            print(
                f"Ticket ID: {temp.tid}, "
                f"Student: {temp.name}, "
                f"Issue: {temp.problem}"
            )
            temp = temp.link


# -----------------------------
# Test Program
# -----------------------------
q = SupportQueue()

q.add_ticket(101, "George", "Login Error")
q.add_ticket(102, "Mary", "WiFi Problem")
q.add_ticket(103, "John", "Password Reset")
q.add_ticket(104, "Sarah", "Portal Access")

print("\nOriginal Queue:")
q.show()

q.urgent_ticket(
    102,
    105,
    "Daniel",
    "Urgent Registration Issue"
)

print("\nAfter Priority Insert:")
q.show()

q.remove_ticket(103)

print("\nAfter Resolving Ticket 103:")
q.show()

middle = q.middle_ticket()

print("\nMiddle Ticket:")
print(
    f"Ticket ID: {middle.tid}, "
    f"Student: {middle.name}"
)

q.reverse()

print("\nReversed Queue:")
q.show()
