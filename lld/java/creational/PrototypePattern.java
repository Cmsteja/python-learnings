package creational;

import java.util.Map;

class PrototypePattern{
    public interface Prototype{
        Prototype clone();
    }

    public class Registry{
        Map<String, Prototype> protoTypeRegistry;

        public void register(String type, Prototype prototype){
            protoTypeRegistry.put(type, prototype);
        }

        public Prototype get(String type){
            return protoTypeRegistry.get(type).clone();
        }
    }

    public class Enemy implements Prototype {
        private String type;
        private int health;
        private double speed;
        private boolean armored;
        private String weapon;

        public Enemy(String type, int health, double speed, boolean armored, String weapon) {
            this.type = type;
            this.health = health;
            this.speed = speed;
            this.armored = armored;
            this.weapon = weapon;
        }

        @Override
        public Enemy clone() {
            return new Enemy(type, health, speed, armored, weapon);
        }

        public void setHealth(int health) {
            this.health = health;
        }

        public void printStats() {
            System.out.println(type + " [Health: " + health + ", Speed: " + speed + ", Armored: " + armored + ", Weapon: " + weapon + "]");
        }
    }


}