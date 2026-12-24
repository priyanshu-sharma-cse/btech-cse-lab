import java.util.Arrays;

/** Sorting and searching — B.Tech DSA lab, Java version. */
public class SortingSearching {
    public static void bubbleSort(int[] a) {
        for (int i = 0; i < a.length; i++)
            for (int j = 0; j < a.length - i - 1; j++)
                if (a[j] > a[j + 1]) { int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t; }
    }

    public static int binarySearch(int[] a, int target) {
        int lo = 0, hi = a.length - 1;
        while (lo <= hi) {
            int mid = (lo + hi) / 2;
            if (a[mid] == target) return mid;
            if (a[mid] < target) lo = mid + 1; else hi = mid - 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] a = {5, 2, 9, 1, 7};
        bubbleSort(a);
        System.out.println("Sorted: " + Arrays.toString(a));
        System.out.println("Index of 7: " + binarySearch(a, 7));
    }
}
