package creational;

//This is similar to factory in factory u use interface here u use abstract classes
class AbstractFactoryPattern{
    interface Button{
        void onClick();
        void paint();
    }

    interface Checkbox{
        void onClick();
        void paint();
    }

    static class MacOsButton implements Button{

        @Override
        public void onClick() {

        }

        @Override
        public void paint() {

        }
    }

    static class MacOsCheckBox implements Checkbox{

        @Override
        public void onClick() {

        }

        @Override
        public void paint() {

        }
    }

    interface Factory{
        Button createButton();
        Checkbox createCheckbox();
    }

    static class GuiFactory implements Factory{
        @Override
        public Button createButton() {
            return new MacOsButton();
        }

        @Override
        public Checkbox createCheckbox() {
            return new MacOsCheckBox();
        }
    }
    public static void main(String[] args){
        GuiFactory guiFactory = new GuiFactory();
        Button button = guiFactory.createButton();
        Checkbox checkBox = guiFactory.createCheckbox();
    }

}