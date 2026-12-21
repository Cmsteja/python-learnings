package behavioral;

/*
 * ITERATOR
 *
 * Use: traverse a collection without exposing its internal representation.
 * When to use: custom collections, lazy traversal, multiple independent traversals, tree/graph walks.
 *
 * Real life: a TV remote on a playlist.
 * - You only have two buttons: "is there a next song?" (hasNext) and "play next" (next).
 * - The remote remembers where you are; you never look at how the playlist is stored.
 * - Another person can hold a second remote at a different position (two iterators).
 * A restaurant menu works the same way: you read dishes one by one, top to bottom,
 * without walking into the kitchen - the menu gives items in order, the kitchen
 * (collection) stays hidden and can be reorganized however it wants.
 *
 * Ask yourself:
 * - Do clients need to walk elements without knowing the structure?
 * - Can several iterators exist at once? (then the position lives in the iterator, not the container)
 * - What happens if the collection changes during iteration? (fail-fast or not)
 * - Would java.util.Iterator/Iterable + for-each give this for free?
 */
public class IteratorPattern {
    public interface Iterator<T> {
        boolean hasNext();
        T next();
    }

    public interface Container<T> {
        Iterator<T> iterator();
    }

    public static class NameRepository implements Container<String> {
        private final String[] names;

        public NameRepository(String... names) {
            this.names = names;
        }

        @Override
        public Iterator<String> iterator() {
            return new NameIterator();
        }

        private class NameIterator implements Iterator<String> {
            private int index = 0;

            @Override
            public boolean hasNext() {
                return index < names.length;
            }

            @Override
            public String next() {
                return names[index++];
            }
        }
    }

    public static void main(String[] args) {
        Container<String> repository = new NameRepository("Surya", "Alex", "Jordan");

        Iterator<String> iterator = repository.iterator();
        while (iterator.hasNext()) {
            System.out.println(iterator.next());
        }
    }
}
