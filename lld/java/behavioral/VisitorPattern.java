package behavioral;

/*
 * VISITOR
 *
 * Use: add new operations to an object structure without modifying the element classes.
 * When to use: many unrelated operations over a fixed set of types - ASTs, exports, pricing.
 * accept(visitor) + visitor.visit(this) = double dispatch.
 *
 * Ask yourself:
 * - Are element types stable while operations keep growing? (visitor wins)
 * - Or do new element types appear often? (visitor loses - every visitor must change)
 * - Could the operation live in the element itself without polluting it?
 * - Does the visitor need element internals? (encapsulation cost)
 */
public class VisitorPattern {
    public interface Visitor {
        void visit(Book book);
        void visit(Fruit fruit);
    }

    public interface Item {
        void accept(Visitor visitor);
    }

    public static class Book implements Item {
        private final String name;
        private final int price;

        public Book(String name, int price) {
            this.name = name;
            this.price = price;
        }

        @Override
        public void accept(Visitor visitor) {
            visitor.visit(this);
        }
    }

    public static class Fruit implements Item {
        private final String name;
        private final int pricePerKg;
        private final int weightKg;

        public Fruit(String name, int pricePerKg, int weightKg) {
            this.name = name;
            this.pricePerKg = pricePerKg;
            this.weightKg = weightKg;
        }

        @Override
        public void accept(Visitor visitor) {
            visitor.visit(this);
        }
    }

    public static class PriceVisitor implements Visitor {
        private int total = 0;

        @Override
        public void visit(Book book) {
            total += book.price;
        }

        @Override
        public void visit(Fruit fruit) {
            total += fruit.pricePerKg * fruit.weightKg;
        }

        public int total() {
            return total;
        }
    }

    public static class PrintVisitor implements Visitor {
        @Override
        public void visit(Book book) {
            System.out.println("Book: " + book.name + " costs " + book.price);
        }

        @Override
        public void visit(Fruit fruit) {
            System.out.println("Fruit: " + fruit.name + " costs " + fruit.pricePerKg + "/kg x " + fruit.weightKg + "kg");
        }
    }

    public static void main(String[] args) {
        Item[] cart = {
            new Book("Clean Code", 45),
            new Fruit("Mango", 120, 2),
            new Book("Design Patterns", 60)
        };

        PriceVisitor priceVisitor = new PriceVisitor();
        PrintVisitor printVisitor = new PrintVisitor();

        for (Item item : cart) {
            item.accept(printVisitor);
            item.accept(priceVisitor);
        }

        System.out.println("Total: " + priceVisitor.total());
    }
}
