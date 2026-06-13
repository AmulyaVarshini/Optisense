'''import numpy as np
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
                center_x, center_y = int(detection[0] * width), int(detection[1] * height)
                w, h = int(detection[2] * width), int(detection[3] * height)
                x, y = int(center_x - w / 2), int(center_y - h / 2)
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
            cv2.putText(image, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return image

def detect_image(image_path, net, classes):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not read the image. Please check the file path.")
        return
    height, width, _ = image.shape
    blob = cv2.dnn.blobFromImage(image, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(net.getUnconnectedOutLayersNames())
    class_ids, confidences, boxes, indexes = process_detections(outs, width, height)
    image = draw_detections(image, class_ids, confidences, boxes, indexes, classes)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    plt.imshow(image_rgb)
    plt.axis('off')
    plt.show()
    cv2.imwrite("output_image.jpg", image)

def detect_video(video_path, net, classes):
    cap = cv2.VideoCapture(video_path if video_path != '0' else 0)
    if not cap.isOpened():
        print("Error: Could not open video.")
        return
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        height, width, _ = frame.shape
        blob = cv2.dnn.blobFromImage(frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
        net.setInput(blob)
        outs = net.forward(net.getUnconnectedOutLayersNames())
        class_ids, confidences, boxes, indexes = process_detections(outs, width, height)
        frame = draw_detections(frame, class_ids, confidences, boxes, indexes, classes)
        cv2.imshow("Object Detection", frame)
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
                print("Error: Could not access the webcam.")
            else:
                ret, frame = cap.read()
                cap.release()
                if ret:
                    image_path = "captured_image.jpg"
                    cv2.imwrite(image_path, frame)
                    print(f"Image captured and saved to {image_path}")
                    detect_image(image_path, net, classes)
                else:
                    print("Error: Could not read frame from webcam.")
        else:
            image_path = input("Enter the image path: ")
            detect_image(image_path, net, classes)

    elif mode == "video":
        use_camera = input("Use webcam? (y/n): ")
        if use_camera.lower() == 'y':
            detect_video(0, net, classes)
        else:
            video_path = input("Enter the video path: ")
            detect_video(video_path, net, classes)
    else:
        print("Invalid mode selected.")'''
        
        
        
        
        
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
                center_x, center_y = int(detection[0] * width), int(detection[1] * height)
                w, h = int(detection[2] * width), int(detection[3] * height)
                x, y = int(center_x - w / 2), int(center_y - h / 2)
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
            cv2.putText(image, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return image

def detect_image(image_path, net, classes):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not read the image. Please check the file path.")
        return
    height, width, _ = image.shape
    blob = cv2.dnn.blobFromImage(image, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(net.getUnconnectedOutLayersNames())
    class_ids, confidences, boxes, indexes = process_detections(outs, width, height)
    image = draw_detections(image, class_ids, confidences, boxes, indexes, classes)

    # 🔥 Resize to fixed size
    fixed_width, fixed_height = 1280, 720
    image_resized = cv2.resize(image, (fixed_width, fixed_height))

    cv2.imshow("Detected Image", image_resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("output_image.jpg", image)

def detect_video(video_path, net, classes):
    cap = cv2.VideoCapture(video_path if video_path != '0' else 0)
    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    # 🔥 Fixed size for display
    fixed_width, fixed_height = 1280, 720  

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        height, width, _ = frame.shape
        blob = cv2.dnn.blobFromImage(frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
        net.setInput(blob)
        outs = net.forward(net.getUnconnectedOutLayersNames())
        class_ids, confidences, boxes, indexes = process_detections(outs, width, height)
        frame = draw_detections(frame, class_ids, confidences, boxes, indexes, classes)

        # 🔥 Resize frame to fixed size
        frame_resized = cv2.resize(frame, (fixed_width, fixed_height))

        cv2.imshow("Object Detection", frame_resized)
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
                print("Error: Could not access the webcam.")
            else:
                ret, frame = cap.read()
                cap.release()
                if ret:
                    image_path = "captured_image.jpg"
                    cv2.imwrite(image_path, frame)
                    print(f"Image captured and saved to {image_path}")
                    detect_image(image_path, net, classes)
                else:
                    print("Error: Could not read frame from webcam.")
        else:
            image_path = input("Enter the image path: ")
            detect_image(image_path, net, classes)

    elif mode == "video":
        use_camera = input("Use webcam? (y/n): ")
        if use_camera.lower() == 'y':
            detect_video(0, net, classes)
        else:
            video_path = input("Enter the video path: ")
            detect_video(video_path, net, classes)
    else:
        print("Invalid mode selected.")

