package structural;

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
