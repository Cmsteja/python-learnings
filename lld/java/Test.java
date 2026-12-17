import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.stream.Collectors;

public class Test {

    // Complete Model
    static class FileItem {
        private final String name;
        private final String type;      // "PDF", "IMAGE", "DOC"
        private final long itemSize;    // in bytes
        private final boolean archived;

        public FileItem(String name, String type, long itemSize, boolean archived) {
            this.name = name;
            this.type = type;
            this.itemSize = itemSize;
            this.archived = archived;
        }

        public String getName() { return name; }
        public String getType() { return type; }
        public long getItemSize() { return itemSize; }
        public boolean isArchived() { return archived; }

        @Override
        public String toString() {
            return name + " (" + type + ", " + itemSize + "B, archived=" + archived + ")";
        }
    }

    public static void main(String[] args) {
        List<FileItem> files = List.of(
                new FileItem("resume.pdf", "PDF", 500, false),
                new FileItem("photo.png", "IMAGE", 2500, false),
                new FileItem("notes.doc", "DOC", 300, true),
                new FileItem("banner.jpg", "IMAGE", 1800, false),
                new FileItem("tax.pdf", "PDF", 1200, true),
                new FileItem("report.pdf", "PDF", 900, false)
        );

        // ==========================================
        // LEVEL 1: Basic Filter, Map, Sum & Match
        // ==========================================

        // Q1: Get a List<FileItem> of all files that are NOT archived.
        List<FileItem> activeFiles = files.stream().filter(fileItem -> !fileItem.isArchived()).toList(); // TODO: replace null with files.stream()...
        System.out.println("Q1 (Active files): " + activeFiles);

        // Q2: Get a List<String> of ONLY the names of all "PDF" files.
        List<String> pdfNames = files.stream().map(FileItem::getName).filter(name -> name.endsWith(".pdf")).toList(); // TODO: files.stream()...
        System.out.println("Q2 (PDF names): " + pdfNames);

        // Q3: Calculate the total itemSize (long) of all NOT archived files.
        long activeTotalSize = files.stream().filter(fileItem -> !fileItem.isArchived()).mapToLong(FileItem::getItemSize).sum(); // TODO: files.stream()...
        long size = files.stream().map(FileItem::getItemSize).reduce(0L, Long::sum);
        System.out.println("Q3 (Active total size): " + activeTotalSize); // Expected: 5700

        // Q4: Check (boolean) if ANY file has an itemSize greater than 2000.
        boolean hasLargeFile = files.stream().anyMatch(fileItem -> fileItem.getItemSize()>2000); // TODO: files.stream()...
        System.out.println("Q4 (Has file > 2000): " + hasLargeFile); // Expected: true


        // ==========================================
        // LEVEL 2: Sorting, Collectors & Grouping
        // ==========================================

        // Q5: Get a List<String> of ALL file names sorted by itemSize (smallest to largest).
        List<String> namesBySizeAsc = files.stream().sorted(Comparator.comparing(FileItem::getItemSize)).map(FileItem::getName).toList(); // TODO: files.stream()...
        System.out.println("Q5 (Names sorted by size): " + namesBySizeAsc);

        // Q6: Find the name of the single LARGEST file (return "None" if empty).
        String largestFileName = files.stream().sorted(Comparator.comparing(FileItem::getItemSize).reversed()).map(FileItem::getName).findFirst().orElse("None"); // TODO: files.stream()...
        System.out.println("Q6 (Largest file): " + largestFileName); // Expected: photo.png

        // Q7: Group all files by their type -> Map<String, List<FileItem>>.
        Map<String, List<FileItem>> filesByType =
                files.stream().collect(Collectors.groupingBy(FileItem::getType));

                ; // TODO: files.stream()...
        System.out.println("Q7 (Grouped by type): " + filesByType);

        // Q8: Create a Map<String, Long> mapping each file's name to its itemSize.
        Map<String, Long> nameToSizeMap = files.stream().collect(Collectors.toMap(FileItem::getName, FileItem::getItemSize)); // TODO: files.stream()...
        System.out.println("Q8 (Name -> Size map): " + nameToSizeMap);
    }
}
