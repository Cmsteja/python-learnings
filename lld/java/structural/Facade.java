package structural;

public class Facade {
    VideoEncoder videoEncoder;
    AudioNormalizer audioNormalizer;
    CloudUploader cloudUploader;
    public Facade() {
        this.videoEncoder = new VideoEncoder();
        this.audioNormalizer = new AudioNormalizer();
        this.cloudUploader = new CloudUploader();
    }
    public class VideoEncoder{
        public String encodeVideo(String s){
            return s+"--Encoded video--";
        }
    }
    public class AudioNormalizer{
        public String normalizer(String s){
            return s+"--Normalized audio--";
        }
    }
    public class CloudUploader{
        public String upload(String s){
            return s+"--uploaded to cloud--";
        }
    }

    public void exportVideo(String s){
        s = videoEncoder.encodeVideo(s);
        s = audioNormalizer.normalizer(s);
        s = cloudUploader.upload(s);
        System.out.println(s);
    }
    public void main(String[] args){
        Facade facade = new Facade();
        facade.exportVideo("Hanuman.mov");
    }
}
