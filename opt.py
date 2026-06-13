'''import sys
import numpy as np
import cv2
import matplotlib.pyplot as plt

def load_yolo(cfg_path, weights_path, names_path):
    net = cv2.dnn.readNet(weights_path, cfg_path)
    with open(names_path, "r") as f:
        classes = [line.strip() for line in f.readlines()]
    return net, classes

def process_detections(outs, width, height, conf_threshold=0.5, nms_threshold=0.4):
    class_ids, confidences, boxes = [], [], []
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > conf_threshold:
                center_x, center_y = int(detection[0]*width), int(detection[1]*height)
                w, h = int(detection[2]*width), int(detection[3]*height)
                x, y = int(center_x - w/2), int(center_y - h/2)
                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)
    indexes = cv2.dnn.NMSBoxes(boxes, confidences, conf_threshold, nms_threshold)
    return class_ids, confidences, boxes, indexes

def draw_detections(image, class_ids, confidences, boxes, indexes, classes):
    if len(indexes) > 0:
        for i in indexes.flatten():
            x, y, w, h = boxes[i]
            label = f"{classes[class_ids[i]]} {confidences[i]:.2f}"
            print(f"Detected: {label}")  # print detected objects
            cv2.rectangle(image, (x,y), (x+w,y+h), (0,255,0), 2)
            cv2.putText(image, label, (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
    return image

def detect_image(image_path, net, classes):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Cannot read image.")
        return
    height, width, _ = image.shape
    blob = cv2.dnn.blobFromImage(image, 0.00392, (320,320), (0,0,0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(net.getUnconnectedOutLayersNames())
    class_ids, confidences, boxes, indexes = process_detections(outs, width, height)
    image = draw_detections(image, class_ids, confidences, boxes, indexes, classes)
    cv2.imwrite("output_image.jpg", image)
    print("Saved output_image.jpg")

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python3 App.py <cfg> <weights> <names> <image>")
        sys.exit(1)

    cfg_path = sys.argv[1]
    weights_path = sys.argv[2]
    names_path = sys.argv[3]
    image_path = sys.argv[4]

    net, classes = load_yolo(cfg_path, weights_path, names_path)
    detect_image(image_path, net, classes)'''
    
import numpy as np
import cv2
import matplotlib.pyplot as plt

def load_yolo():
    net = cv2.dnn.readNet("yolov4.weights", "yolov4.cfg")
    with open("coco.names", "r") as f:
        classes = [line.strip() for line in f.readlines()]
    return net, classes

def process_detections(outs, width, height, conf_threshold=0.5, nms_threshold=0.4):
    class_ids, confidences, boxes = [], [], []
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > conf_threshold:
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)

                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)

    indexes = cv2.dnn.NMSBoxes(boxes, confidences, conf_threshold, nms_threshold)
    return class_ids, confidences, boxes, indexes

def draw_detections(image, class_ids, confidences, boxes, indexes, classes):
    if len(indexes) > 0:
        for i in indexes.flatten():
            x, y, w, h = boxes[i]
            label = f"{classes[class_ids[i]]} {confidences[i]:.2f}"
            color = (0, 255, 0)
            cv2.rectangle(image, (x, y), (x + w, y + h), color, 2)
            cv2.putText(image, label, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return image

def detect_image(image_path, net, classes):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not read the image. Check the file path.")
        return

    height, width, _ = image.shape
    blob = cv2.dnn.blobFromImage(image, 0.00392, (416, 416),
                                 (0, 0, 0), True, crop=False)

    net.setInput(blob)
    outs = net.forward(net.getUnconnectedOutLayersNames())

    class_ids, confidences, boxes, indexes = process_detections(
        outs, width, height)

    image = draw_detections(image, class_ids,
                            confidences, boxes, indexes, classes)

    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    plt.imshow(image_rgb)
    plt.axis('off')
    plt.show()

    cv2.imwrite("output_image.jpg", image)


# 🔥 Detect video (with frame resize according to screen resolution)
def detect_video(video_path, net, classes):
    cap = cv2.VideoCapture(video_path if video_path != '0' else 0)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    # 🟢 Your screen resolution
    screen_width, screen_height = 1366, 768

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # 🔥 Resize to match screen resolution
        frame = cv2.resize(frame, (screen_width, screen_height))

        height, width, _ = frame.shape
        blob = cv2.dnn.blobFromImage(
            frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False)

        net.setInput(blob)
        outs = net.forward(net.getUnconnectedOutLayersNames())

        class_ids, confidences, boxes, indexes = process_detections(
            outs, width, height)

        frame = draw_detections(
            frame, class_ids, confidences, boxes, indexes, classes)

        cv2.imshow("Object Detection - YOLOv4", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    net, classes = load_yolo()

    mode = input("Enter 'image' for image detection or 'video' for video detection: ")

    if mode == "image":
        use_camera = input("Use webcam? (y/n): ")
        if use_camera.lower() == 'y':
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                print("Error: Could not access webcam.")
            else:
                ret, frame = cap.read()
                cap.release()
                if ret:
                    cv2.imwrite("captured_image.jpg", frame)
                    print("Image saved as captured_image.jpg")
                    detect_image("captured_image.jpg", net, classes)
                else:
                    print("Error: Webcam read failed.")
        else:
            image_path = input("Enter image path: ")
            detect_image(image_path, net, classes)

    elif mode == "video":
        use_camera = input("Use webcam? (y/n): ")
        if use_camera.lower() == 'y':
            detect_video(0, net, classes)
        else:
            video_path = input("Enter video path: ")
            detect_video(video_path, net, classes)

    else:
        print("Invalid mode selected.")


