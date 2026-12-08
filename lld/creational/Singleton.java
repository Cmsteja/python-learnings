class Singleton{

    class EagerSingleton{
        private static EagerSingleton singleton;
        private EagerSingleton(){    }
        public EagerSingleton getSingleton() {

            return singleton;
        }
    }

    class BillplughSingleton{
        private static class BillplughSingletonHelper{
            private static final BillplughSingleton INSTANCE = new BillplughSingleton();
        }
        private BillplughSingleton(){}
        public BillplughSingleton getInstance(){
            return BillplughSingletonHelper.INSTANCE;
        }
    }

    class ThreadSafeSingleton{
        private static ThreadSafeSingleton singleton;
        private ThreadSafeSingleton(){}

        public static synchronized ThreadSafeSingleton getSingleton() {
            if (singleton == null){
                this.singleton = new ThreadSafeSingleton();
            }
            return singleton;
        }
    }

}