package behavioral;

import java.util.Map;

/*
 * STRATEGY
 *
 * Use: make a family of algorithms interchangeable behind one interface.
 * When to use: behavior should be pluggable - payment providers, routing, comparators, compression.
 *
 * Ask yourself:
 * - Is there an if/else/switch over algorithms that keeps growing?
 * - Does the client pick the algorithm, or does the object transition by itself? (else State)
 * - Does the strategy need context data? (pass a context object, don't store state in the strategy)
 * - Do you need a default/fallback strategy?
 */
public class StrategyPattern {
    public interface Strategy{
        public void call(String random);
    }
    public class Vodafone implements Strategy{

        @Override
        public void call(String random) {
            System.out.printf("vodafone "+random);
        }
    }
    public class Idea implements Strategy{

        @Override
        public void call(String random) {
            System.out.printf("idea "+random);
        }
    }
    private final Map<String, Strategy> strategies = Map.of(
            "VODAFONE", new Vodafone(),
            "IDEA", new Idea());
    public void call(String provider, String reciever) {
        Strategy strategy = strategies.getOrDefault(provider, strategies.get("IDEA"));
        strategy.call(reciever);
    }

     void main(String[] args) {
        this.call("IDEA","surya");
    }
}
