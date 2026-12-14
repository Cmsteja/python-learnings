class Singleton{

    static class EagerSingleton{
        private static final EagerSingleton singleton = new EagerSingleton();
        private EagerSingleton(){    }
        public static EagerSingleton getSingleton() {

            return singleton;
        }
    }

    static class BillplughSingleton{
        private static class BillplughSingletonHelper{
            private static final BillplughSingleton INSTANCE = new BillplughSingleton();
        }
        private BillplughSingleton(){}
        public BillplughSingleton getInstance(){
            return BillplughSingletonHelper.INSTANCE;
        }
    }

    static class ThreadSafeSingleton{
        private static ThreadSafeSingleton singleton;
        private ThreadSafeSingleton(){}

        public static synchronized ThreadSafeSingleton getSingleton() {
            if (singleton == null){
                singleton = new ThreadSafeSingleton();
            }
            return singleton;
        }
    }

}