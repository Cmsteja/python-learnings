package behavioral;

/*
 * STATE
 *
 * Use: change an object's behavior when its internal state changes - it looks like it changed class.
 * When to use: behavior depends on a state machine - order lifecycle, vending machine, TCP connection.
 *
 * Ask yourself:
 * - Does behavior differ per state and do transitions happen at runtime?
 * - Who owns transitions - the context or the states? (pick one and stay consistent)
 * - Is every state reachable and exitable? (draw the state diagram first)
 * - Are there terminal states? (return this, not null)
 * - Is it really State, or just Strategy the client picks? (states transition themselves, strategies don't)
 */
public class StatePattern {
    public interface State {
        void process(String message);
        State next();
    }

    public static class State1 implements State {

        @Override
        public State next() {
            return new State2();
        }

        @Override
        public void process(String message) {
            System.out.println("State1 processing: " + message);
        }
    }

    public static class State2 implements State {

        @Override
        public State next() {
            return this;
        }

        @Override
        public void process(String message) {
            System.out.println("State2 processing: " + message);
        }
    }

    public static class Context {
        private State state;

        public Context(State state) {
            this.state = state;
        }

        public void process(String message) {
            state.process(message);
            state = state.next();
        }
    }

    public static void main(String[] args) {
        Context context = new Context(new State1());
        context.process("Hi");
        context.process("Bye");
        context.process("Again");
    }
}
