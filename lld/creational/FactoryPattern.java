class FactoryPattern{

    private interface demo{
        public void helloWorld();
    }

    class Human implements demo{
        public Human(){}
        @java.lang.Override
        public void helloWorld() {
            System.out.println("Hello world")
        }
    }

    class Dog implements demo{
        public Dog(){}
        @java.lang.Override
        public void helloWorld() {
            System.out.println("Hello world")
        }
    }

    public static void main(String[] args){
        Demo obj = new Human();

    }

}