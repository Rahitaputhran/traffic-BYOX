CampusFlow

Since I currently do not have access to a physical CCTV or IP camera, I plan to simulate a live camera feed using a pre-recorded traffic video.

I will use two laptops connected to the same Wi-Fi network.

 Laptop 1 
- Stores and plays the pre-recorded traffic video.
- Uses Python, OpenCV and Flask to read the video frame by frame.
- Converts the frames into JPEG format.
- Streams the frames over the local network using an HTTP video stream.

  Laptop 2 
- Receives the video stream through the network using its IP address.
- Uses OpenCV's `VideoCapture()` function to access the incoming stream.
- Extracts individual frames for further processing.
