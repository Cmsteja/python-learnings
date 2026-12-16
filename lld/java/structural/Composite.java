package structural;
// Composite pattern: treat individual objects and groups of objects uniformly.
// Useful for a file system, where a FileItem is either a File (leaf) or a Folder (composite).


import java.util.ArrayList;
import java.util.List;

// Component: FileItem | Leaf: File | Composite: Folder
public class Composite {
    public interface FileItem{
        public int getSize();
        public void printDirectory(String indent);
        public void delete();
    }
    public class File implements FileItem{
        private final String name;
        private final int size;

        public File(String name, int size) {
            this.name = name;
            this.size = size;
        }

        @Override
        public int getSize() {
            return size;
        }

        @Override
        public void printDirectory(String indent) {
            System.out.println(indent+"-"+name+" ("+size+" KB)");
        }

        @Override
        public void delete() {
            System.out.println("Deleting file: " + name);
        }
    }

    public class Folder implements FileItem{
        List<FileItem> children = new ArrayList<>();
        private final String name;

        public Folder(String name) {
            this.name = name;
        }
        public void addFile(FileItem fileItem){
            children.add(fileItem);
        }

        public boolean removeFile(FileItem fileItem){
            return children.remove(fileItem);
        }

        @Override
        public int getSize() {
            return children.stream().mapToInt(FileItem::getSize).sum();
        }

        @Override
        public void printDirectory(String indent) {
            System.out.println(indent+"+"+name+"/");
            for(FileItem fileItem:children){
                fileItem.printDirectory(indent+"    ");
            }
        }

        @Override
        public void delete() {
            for (FileItem fileItem: children){
                fileItem.delete();
            }
            children.clear();
            System.out.println("Deleting folder: " + name);
        }
    }

    public  void main(String [] args){
        FileItem file = new File("testFile",10);
        FileItem secondFile = new File("secondFile",20);
        Folder folder = new Folder("testFolder");
        folder.addFile(file);
        folder.addFile(secondFile);
        folder.printDirectory("");
        System.out.println(folder.getSize());
        folder.removeFile(secondFile);
        System.out.println(folder.getSize());
        file.printDirectory("");
    }


}
