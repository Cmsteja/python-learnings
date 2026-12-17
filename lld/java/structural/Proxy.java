package structural;

import java.util.Objects;

public class Proxy {
    public interface DocumentService{
        public void read(String docId, String userRole);
    }
    public class RealService implements DocumentService{

        @Override
        public void read(String docId, String userRole) {
            System.out.println("Reading the doc: "+docId);
        }
    }
    public class AccessProxy implements DocumentService{
        private RealService realService;
        String accessRole;
        public AccessProxy(String accessRole){
            this.accessRole = accessRole;
        }



        @Override
        public void read(String docId, String userRole) {
            if (!Objects.equals(userRole, accessRole)){
                System.out.println("AccessDenied");
                return;
            }
            if (realService==null){
                realService = new RealService();
            }

            realService.read(docId, userRole);

        }
    }

     void main(String[] args) {
        DocumentService accessProxy = new AccessProxy("normal");

        accessProxy.read("docId","admin");
         accessProxy.read("docId","normal");


    }
}
