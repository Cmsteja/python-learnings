package structural;

import java.util.HashMap;
import java.util.Map;

public class Flyweight {
    //Intrensic Values
    private final char symbol;
    private final String fontFamily;
    private final int fontSize;

    public Flyweight(char symbol, String fontFamily, int fontSize) {
        this.symbol = symbol;
        this.fontFamily = fontFamily;
        this.fontSize = fontSize;
    }
    //Printing Intrensic Values
    public void renderAt(int row, int col) {
        System.out.printf("'%c' [%s, %dpt] at (%d, %d)%n",
                symbol, fontFamily, fontSize, row, col);
    }

    //This factory is for storing Extrensic Values
    public static class Factory {
        private final Map<String, Flyweight> pool = new HashMap<>();

        public Flyweight getGlyph(char symbol, String fontFamily, int fontSize) {
            String key = symbol + "|" + fontFamily + "|" + fontSize;
            return pool.computeIfAbsent(key,
                    k -> new Flyweight(symbol, fontFamily, fontSize));
        }

        public int poolSize() {
            return pool.size();
        }
    }

    public static class PlacedGlyph {
        private final Flyweight flyweight;
        private final int row;
        private final int col;

        public PlacedGlyph(Flyweight flyweight, int row, int col) {
            this.flyweight = flyweight;
            this.row = row;
            this.col = col;
        }

        public void draw() {
            flyweight.renderAt(row, col);
        }
    }

    public static void main(String[] args){
        Factory factory = new Factory();
        Flyweight flyweight1 = factory.getGlyph('a',"FF1",1);
        Flyweight flyweight2 = factory.getGlyph('a',"FF1",1);
        //Here if u can see the flyweight1 and flyweight2 are not creating new objects instead reusing
        Flyweight flyweight3 = factory.getGlyph('c',"FF3",1);
        PlacedGlyph p1 = new PlacedGlyph(flyweight1,0,0);
        PlacedGlyph p2 = new PlacedGlyph(flyweight2,0,1);
        PlacedGlyph p3  = new PlacedGlyph(flyweight3, 1,2);
        p1.draw();

    }
}
