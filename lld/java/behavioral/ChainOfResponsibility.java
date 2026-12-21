package behavioral;

/*
 * CHAIN OF RESPONSIBILITY
 *
 * Use: send a request along a chain until a handler processes it - sender doesn't know the receiver.
 * When to use: middleware/filters, validation pipelines, log levels, approval flows.
 *
 * Ask yourself:
 * - Can several handlers be interested in order? (chain) or exactly one chosen? (strategy)
 * - Should each handler pass, handle, or stop the request?
 * - What happens when nobody handles it? (silent drop vs fallback handler)
 * - Is the order fixed or configured at runtime?
 */
public class ChainOfResponsibility {
    public abstract static class Handler {
        protected Handler next;

        public Handler setNext(Handler next) {
            this.next = next;
            return next;
        }

        public abstract void handle(String request);
    }

    public static class AuthHandler extends Handler {
        @Override
        public void handle(String request) {
            if (!request.startsWith("token")) {
                System.out.println("Auth: rejected -> " + request);
                return;
            }
            System.out.println("Auth: ok");
            if (next != null) next.handle(request);
        }
    }

    public static class RateLimitHandler extends Handler {
        @Override
        public void handle(String request) {
            if (request.contains("spam")) {
                System.out.println("RateLimit: blocked -> " + request);
                return;
            }
            System.out.println("RateLimit: ok");
            if (next != null) next.handle(request);
        }
    }

    public static class LoggingHandler extends Handler {
        @Override
        public void handle(String request) {
            System.out.println("Logging: handled " + request);
        }
    }

    public static void main(String[] args) {
        Handler chain = new AuthHandler();
        chain.setNext(new RateLimitHandler()).setNext(new LoggingHandler());

        chain.handle("token-123 hello");
        chain.handle("no-token hello");
        chain.handle("token-123 spam");
    }
}
