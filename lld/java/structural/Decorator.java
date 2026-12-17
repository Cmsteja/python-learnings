package structural;

//Do I already have a core object with a clean interface that I want to wrap?
//If you're picking one implementation out of several or coordinating a whole subsystem, look at Strategy/Factory or Facade instead.
//
//Can behaviors be combined in multiple ways (0, 1, 2, or more layers)?
//Decorator shines when combinations multiply (e.g., metrics + retry + caching). If there's only one non-combinable behavior per case, it may be overkill.
//
//Does the order of execution matter—and can I define it clearly?
//Wrapping Retry(Metrics(Client)) counts retries on each attempt, whereas Metrics(Retry(Client)) measures the whole call including retries. Make sure the stacking order is intentional.
//
//Will callers still treat the wrapped object identically to the unwrapped one?
//Every decorator must implement the same interface and not surprise callers with unexpected side effects or broken identity assumptions.
//
//Can each decorator stay small and single-purpose?
//If a decorator starts accumulating complex branching logic or reaching into internals of the wrapped class, your abstraction boundary is leaking.
//
//Is the added indirection worth it compared to a simple function, helper, or switch?
//In Java, if you have two static cases and zero plans for dynamic composition, a straightforward class or helper method keeps the codebase easier to read.

public class Decorator {

    public interface LogPrinter{
         void print(String entry);
    }

    public class ConsolePrinter implements LogPrinter{

        @Override
        public void print(String entry) {
            System.out.println(entry);
        }
    }

    public abstract class PrinterDecorator implements LogPrinter{
        LogPrinter delegate;
        public PrinterDecorator(LogPrinter logPrinter){
            this.delegate = logPrinter;
        }
        @Override
        public void print(String entry){
            delegate.print(entry);
        }
    }
    public class EncryptPrinterDecorator extends PrinterDecorator{

        public EncryptPrinterDecorator(LogPrinter logPrinter) {
            super(logPrinter);
        }
        public void print(String entry){
            //encrypt entry
            super.print(entry+"Is encrypted");
        }
    }

    public void main(String [] args){
        LogPrinter printer = new ConsolePrinter();

        if(true){
            printer = new EncryptPrinterDecorator(printer);
        }
        printer.print("Hello Surya");
    }

}
