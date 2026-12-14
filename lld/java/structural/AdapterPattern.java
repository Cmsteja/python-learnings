package structural;

// ADAPTER PATTERN (structural)
//
// INTENT:
// Convert the interface of a class into another interface the client
// expects. Adapter lets classes work together that otherwise could not,
// because of incompatible interfaces.
//
// PROBLEM IT SOLVES:
// You already have working code with its own API (OldPaymentGateway,
// which charges in paise via processLegacyCharge), but the rest of your
// app expects a different API (NewPaymentGateway.pay(amount in rupees)).
// You CANNOT or SHOULD NOT change either side:
// - old code is legacy / third-party / already in production.
// - new code already depends on the new interface.
// So you put a translator in the middle.
//
// KEY MOVE:
// Wrap the old object inside a new class that implements the interface
// the client wants, and translate the call inside (rupees -> paise here).
// Client talks to Target, Target is implemented by Adapter,
// Adapter delegates to Adaptee.
//
// PARTICIPANTS (mapped to this file):
// - Target .... NewPaymentGateway  -> what the client already uses
// - Adaptee ... OldPaymentGateway  -> the existing incompatible class
// - Adapter ... OldGatewayAdapter  -> implements Target, wraps Adaptee
// - Client .... checkout()         -> only knows Target
//
// HUMAN EXAMPLE:
// A travel plug adapter. The Indian socket (client side) and your
// US laptop charger (adaptee) were not built for each other.
// The plug adapter translates without changing the socket OR the laptop.
// Another one: a translator between two people who speak different languages.
//
// WHERE YOU CAN USE IT:
// - Integrate a legacy or 3rd-party library without touching its code.
// - Unify several different vendor APIs behind one interface
//   (Stripe, Razorpay, OldGateway all look the same to checkout()).
// - JDK examples:
//   InputStreamReader   adapts InputStream to Reader
//   Collections.list()  adapts Enumeration to List
//   Arrays.asList()     adapts array to List
// - Mobile app reusing an old C#/Python service via a thin wrapper.
//
// RULE OF THUMB:
// "I HAVE this, but the code WANTS that" -> Adapter.
// One side already exists and cannot change; you only add the translator.
//
// ADAPTER vs SIBLINGS:
// - Adapter   : make EXISTING incompatible interfaces work (fix after).
// - Bridge    : split two hierarchies BY DESIGN; both extend freely.
// - Decorator : wrap to ADD behavior; SAME interface in and out.
// - Facade    : simplify a whole subsystem behind one easy API;
//               no interface translation, just convenience.
//
// EXERCISE:
// Add a second adaptee, e.g. StripeGateway with its own method
// chargeInDollars(String currency, long cents), then write
// StripeAdapter implements NewPaymentGateway.
// checkout() should not change at all.

public class AdapterPattern {

    // TARGET: the modern interface the client already uses.
    // Everything in the app is written against this.
    interface NewPaymentGateway {
        String pay(double amount);
    }

    // ADAPTEE: existing old gateway with its own method signature.
    // Pretend this is legacy code you are not allowed to touch.
    static class OldPaymentGateway {
        public String processLegacyCharge(int paise) {
            return "OldGateway charged " + paise + " paise";
        }
    }

    // ADAPTER: implements Target, wraps Adaptee, and translates the call.
    // This is the plug adapter between the socket and the laptop.
    static class OldGatewayAdapter implements NewPaymentGateway {
        private final OldPaymentGateway oldGateway;

        public OldGatewayAdapter(OldPaymentGateway oldGateway) {
            this.oldGateway = oldGateway;
        }

        @Override
        public String pay(double amount) {
            // Translation happens HERE: rupees (double) -> paise (int).
            int paise = (int) Math.round(amount * 100);
            return oldGateway.processLegacyCharge(paise);
        }
    }

    // CLIENT: calls NewPaymentGateway without knowing
    // OldPaymentGateway exists at all.
    static void checkout(NewPaymentGateway gateway, double amount) {
        System.out.println(gateway.pay(amount));
    }

    public static void main(String[] args) {
        OldPaymentGateway oldGateway = new OldPaymentGateway();
        NewPaymentGateway adapter = new OldGatewayAdapter(oldGateway);
        checkout(adapter, 199.50);
    }
}
