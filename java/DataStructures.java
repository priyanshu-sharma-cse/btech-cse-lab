import java.util.ArrayDeque;
import java.util.Deque;

/** Stack, queue and singly linked list — B.Tech DSA lab, Java version. */
public class DataStructures {
    static class Node {
        int value; Node next;
        Node(int value) { this.value = value; }
    }

    static class LinkedList {
        Node head;
        void append(int value) {
            Node node = new Node(value);
            if (head == null) { head = node; return; }
            Node cur = head;
            while (cur.next != null) cur = cur.next;
            cur.next = node;
        }
        void reverse() {
            Node prev = null, cur = head;
            while (cur != null) { Node next = cur.next; cur.next = prev; prev = cur; cur = next; }
            head = prev;
        }
        void print() {
            for (Node cur = head; cur != null; cur = cur.next)
                System.out.print(cur.value + " -> ");
            System.out.println("null");
        }
    }

    public static void main(String[] args) {
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1); stack.push(2);
        System.out.println("Stack pop: " + stack.pop());       // LIFO -> 2

        Deque<Integer> queue = new ArrayDeque<>();
        queue.offer(1); queue.offer(2);
        System.out.println("Queue poll: " + queue.poll());     // FIFO -> 1

        LinkedList list = new LinkedList();
        list.append(1); list.append(2); list.append(3);
        list.reverse();
        list.print();                                          // 3 -> 2 -> 1 -> null
    }
}
