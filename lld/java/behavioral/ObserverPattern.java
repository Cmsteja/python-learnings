package behavioral;

import java.util.ArrayList;
import java.util.List;

/*
 * OBSERVER (in-process pub/sub)
 *
 * Use: notify many interested objects automatically when one object changes.
 * When to use: one event, many reactors - UI listeners, event buses, notifications.
 *
 * Ask yourself:
 * - Do multiple objects need to know about one object's change?
 * - Can subscribers be added/removed at runtime? (then keep attach AND detach)
 * - Does the subject need to know subscribers directly? (if not, put a broker between them)
 * - Who cleans up observers nobody needs anymore? (lapsed-listener memory leak)
 */
public class ObserverPattern {
    public interface Subscriber {
        void action(String message);
    }

    public class Sms implements Subscriber {

        @Override
        public void action(String message) {
            System.out.println("SMS was sent for message: " + message);
        }
    }

    public class Whatsapp implements Subscriber {

        @Override
        public void action(String message) {
            System.out.println("Whatsapp was sent for message: " + message);
        }
    }

    public class Publisher {
        List<Subscriber> subscriberList = new ArrayList<>();

        public void addSubscriber(Subscriber subscriber) {
            subscriberList.add(subscriber);
        }

        public void triggerAction(String message) {
            subscriberList.forEach(subscriber -> subscriber.action(message));
        }

    }
    public void main(String[] args) {
        Publisher publisher = new Publisher();
        publisher.addSubscriber(new Sms());
        publisher.addSubscriber(new Whatsapp());
        publisher.triggerAction("Hello Surya");
    }
}
