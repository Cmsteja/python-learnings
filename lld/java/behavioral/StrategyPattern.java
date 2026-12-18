package behavioral;

import java.util.Map;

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
