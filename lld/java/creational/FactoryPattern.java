package creational;

class FactoryPattern{

    private interface demo{
        public void helloWorld();
    }

    static class Human implements demo{
        public Human(){}
        @java.lang.Override
        public void helloWorld() {
            System.out.println("Hello world");
        }
    }

    static class Dog implements demo{
        public Dog(){}
        @Override
        public void helloWorld() {
            System.out.println("Hello world");
        }
    }

    public static void main(String[] args){
        demo obj = new Human();
        demo obj2 = new Dog();

    }

}