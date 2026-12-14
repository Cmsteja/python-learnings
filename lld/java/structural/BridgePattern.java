package structural;

// BRIDGE PATTERN (structural)
//
// INTENT:
// Decouple an abstraction from its implementation so both can vary
// independently.
//
// PROBLEM IT SOLVES:
// You have two independent dimensions of variation. Here:
//   "what you control with" (Remote)  x  "what you control" (Device)
// With pure inheritance you must write one class per combination:
//   TVRemote, RadioRemote, AdvancedTVRemote, AdvancedRadioRemote ...
// That is N * M classes, and every new device or remote multiplies again.
// Bridge turns it into N + M classes, mixable at runtime.
//
// KEY MOVE:
// Composition instead of inheritance.
// A Remote "HAS A" Device (that field is the bridge),
// instead of a TVRemote "IS A" TV.
//
// PARTICIPANTS (mapped to this file):
// - Abstraction........ Remote          -> high-level control
// - Refined Abstraction AdvancedRemote  -> extra features (mute)
// - Implementor........ Device          -> interface for the work
// - Concrete Implementors TV, Radio    -> actual implementations
//
// HUMAN EXAMPLE:
// A TV remote only knows "power" and "volume up".
// The TV or Radio knows how to actually do it.
// - Same remote works with TV or Radio.
// - Same TV works with a basic or an advanced remote.
//
// WHERE YOU CAN USE IT:
// - UI themes:      Window (abstraction)  x Theme (implementor)
// - Payments:       Checkout (abstraction) x PaymentGateway (implementor)
// - Databases:      Repository (abstraction) x SQLDriver (implementor)
// - Shapes:         Shape (abstraction)   x Color/Renderer (implementor)
// - Messaging:      Message type (text, image) x Channel (email, sms, push)
//
// RULE OF THUMB:
// Whenever you notice "N kinds of X" AND "M kinds of Y"
// and any X can pair with any Y -> Bridge.
//
// BRIDGE vs SIBLINGS:
// - Bridge   : split two hierarchies by design; both extend independently.
// - Adapter  : make an EXISTING incompatible interface work (fix later).
// - Strategy : swap ONE algorithm inside a class (same shape, different purpose).
//
// EXERCISE:
// Add "class Projector implements Device".
// You instantly get Projector x Remote and Projector x AdvancedRemote
// with zero changes to the Remote classes.

public class BridgePattern {

    // IMPLEMENTOR: the "who does the work" side of the bridge.
    // It is just an interface: any device can join later without
    // touching the Remote classes.
    interface Device {
        void turnOn();
        void turnOff();
        void setVolume(int percent);
        int getVolume();
    }

    // CONCRETE IMPLEMENTOR A: a real device with its own logic.
    static class TV implements Device {
        private int volume;

        @Override
        public void turnOn() {
            System.out.println("TV on");
        }

        @Override
        public void turnOff() {
            System.out.println("TV off");
        }

        @Override
        public void setVolume(int percent) {
            volume = Math.max(0, Math.min(100, percent));
            System.out.println("TV volume " + volume);
        }

        @Override
        public int getVolume() {
            return volume;
        }
    }

    // CONCRETE IMPLEMENTOR B: another device, same contract.
    static class Radio implements Device {
        private int volume;

        @Override
        public void turnOn() {
            System.out.println("Radio on");
        }

        @Override
        public void turnOff() {
            System.out.println("Radio off");
        }

        @Override
        public void setVolume(int percent) {
            volume = Math.max(0, Math.min(100, percent));
            System.out.println("Radio volume " + volume);
        }

        @Override
        public int getVolume() {
            return volume;
        }
    }

    // ABSTRACTION: the "what you control" side.
    // Notice: it never says TV or Radio. It only talks to Device.
    // This Device field IS the bridge.
    static class Remote {
        protected final Device device;

        Remote(Device device) {
            this.device = device;
        }

        void togglePower(boolean on) {
            if (on) {
                device.turnOn();
            } else {
                device.turnOff();
            }
        }

        void volumeUp() {
            device.setVolume(device.getVolume() + 10);
        }

        void volumeDown() {
            device.setVolume(device.getVolume() - 10);
        }
    }

    // REFINED ABSTRACTION: a fancier remote.
    // New feature (mute) with ZERO changes to TV or Radio.
    static class AdvancedRemote extends Remote {
        AdvancedRemote(Device device) {
            super(device);
        }

        void mute() {
            device.setVolume(0);
        }
    }

    public static void main(String[] args) {
        // Basic remote + TV
        Remote basicRemote = new Remote(new TV());
        basicRemote.togglePower(true);
        basicRemote.volumeUp();

        // Advanced remote + Radio (any remote with any device)
        AdvancedRemote advancedRemote = new AdvancedRemote(new Radio());
        advancedRemote.togglePower(true);
        advancedRemote.volumeUp();
        advancedRemote.mute();

        // Mixing at runtime: no new class needed for this combo.
        Remote swapped = new AdvancedRemote(new TV());
        swapped.togglePower(true);
    }
}
