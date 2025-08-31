# from flask import Flask, render_template, request
# import cv2
# import numpy as np
# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# from email.mime.image import MIMEImage
# from email.mime.base import MIMEBase
# from email import encoders
# from tensorflow.keras.preprocessing import image
# import tensorflow as tf
# from tensorflow import keras
# from flask_sqlalchemy import SQLAlchemy
# from datetime import datetime, timedelta
# from pytz import timezone

# app = Flask(__name__, static_folder='assets', template_folder='templates')
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notifications.db'  # Use SQLite for simplicity
# db = SQLAlchemy(app)

# # Notification model to store records
# class Notification(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     sent_time = db.Column(db.DateTime, default=datetime.utcnow)
#     content = db.Column(db.Text)

# # Load the trained models
# accident_model = tf.keras.models.load_model('accidents.h5')  # Replace with the actual path to your saved accident detection model
# # anomaly_model = keras.models.load_model('YOUR_MODEL_PATH')  # Replace with the actual path to your anomaly detection model

# # Set the image dimensions (assuming the same as used during training)
# img_height = 250
# img_width = 250

# # Define class names (replace with your actual class names)
# class_names = ["Non Accident", "Accident"]

# receiver_email = 'ambika.sanap@vit.edu.in'  # Receiver email address

# # Assuming your server is running in a different timezone (e.g., UTC)
# server_timezone = timezone('UTC')
# indian_timezone = timezone('Asia/Kolkata')

# @app.route("/<a>")
# def k1(a):
#     t = a + ".html"
#     return render_template(t)

# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     video_path = request.form['video_path']

#     # Process the video for accident detection and anomaly detection
#     notify = process_video(video_path)

#     # Display SweetAlert notification
#     display_sweetalert(notify)

#     return render_template('records.html', message=notify)

# def process_video(video_path):
#     cap = cv2.VideoCapture(video_path)

#     overall_accident_score = 0
#     overall_anomaly_score = 0
#     frame_count = 0

#     while cap.isOpened():
#         ret, frame = cap.read()

#         if not ret:
#             break

#         # Preprocess the frame for accident model prediction
#         img_accident = cv2.resize(frame, (img_height, img_width))
#         img_array_accident = image.img_to_array(img_accident)
#         img_array_accident = np.expand_dims(img_array_accident, axis=0)
#         img_array_accident /= 255.0  # Normalize pixel values

#         # Make predictions for accident detection
#         predictions_accident = accident_model.predict(img_array_accident)
#         accident_score = predictions_accident[0, class_names.index('Accident')]

       

#         # Accumulate scores for each frame
#         overall_accident_score += accident_score
#         frame_count += 1

#         # Check for accident and anomaly and send notification
#         if frame_count > 10:  # Send notification after processing 10 frames
#             avg_accident_score = overall_accident_score / frame_count
            

#             if avg_accident_score > 0.5 :
#                 # Output notification to console
#                 print('Notification: Alert !!  Accident  detected')

#                 # Save record to the database
#                 save_notification_record('Accident Detected', video_path)

#                 # Send email notification with structured content
#                 send_notification(receiver_email, 'Alert !! Urgent !!', 'Accident Detected',
#                                   'An accident has been detected in the video. Immediate attention is required.'
#                                   'Please take the necessary actions to ensure safety. \n\n'
#                                   'Video: ' + video_path)  # Include video path in the email
#                 cap.release()
#                 return 'Notification sent: Alert !!  Accident  detected'

#     cap.release()
#     return 'No accident detected'



# def save_notification_record(content, additional_info):
#     # Save record to the database
#     ist_time = datetime.now(server_timezone).astimezone(indian_timezone)
#     notification = Notification(content=f'{content} - {additional_info}', sent_time=ist_time)
#     db.session.add(notification)
#     db.session.commit()

# def send_notification(receiver_email, subject, body, additional_info):
#     # Replace these with your Gmail credentials
#     sender_email = 'aksanap2002@gmail.com'  # Your Gmail email address
#     sender_password = 'jinq bdcg aolb xeik'  # Your Gmail password

#     msg = MIMEMultipart()
#     msg['From'] = sender_email
#     msg['To'] = receiver_email
#     msg['Subject'] = f'🚨 {subject}'  # Adding an alert symbol to the subject

#     # Structured email content
#     email_content = f'''
#     <html>
#         <body>
#             <p>Dear User,</p>
#             <p>🚨 {body}</p>  
#             <p>{additional_info}</p>
#             <p>Stay Safe,</p>
#             <p>Satark</p>
#         </body>
#     </html>
#     '''

#     msg.attach(MIMEText(email_content, 'html'))

#     # Save the current time in IST
#     ist_time = datetime.now(server_timezone).astimezone(indian_timezone)
    
#     # Save record to the database with IST time
#     save_notification_record('Email Sent', ist_time)

#     server = smtplib.SMTP('smtp.gmail.com', 587)
#     server.starttls()
#     server.login(sender_email, sender_password)

#     text = msg.as_string()
#     server.sendmail(sender_email, receiver_email, text)

#     server.quit()

# def display_sweetalert(message):
#     script = f'''
#         Swal.fire({{
#             title: 'Status',
#             text: '{message}',
#             icon: 'error',
#             confirmButtonText: 'OK',
#             customClass: {{
#                 title: 'sweet-alert-title',
#                 content: 'sweet-alert-content',
#                 confirmButton: 'sweet-alert-confirm-button'
#             }},
#             showCancelButton: false,
#             allowOutsideClick: false
#         }});
#     '''
#     return script

# # Notification history route
# @app.route('/notification_history')
# def notification_history():
#     # Fetch all notification records from the database
#     notifications = Notification.query.all()

#     return render_template('notification_history.html', notifications=notifications)

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()  # Create the database tables

#     app.run(debug=True)



# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Document</title>
    

#     <!-- Stylesheets for Satark website -->
#     <!-- Bootstrap CSS -->
#     <link rel="stylesheet" type="text/css" href="/assets/css/bootstrap.css" />
#     <!-- Google Fonts -->
#     <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">
#     <!-- Owl Carousel CSS -->
#     <link rel="stylesheet" type="text/css" href="https://cdnjs.cloudflare.com/ajax/libs/OwlCarousel2/2.3.4/assets/owl.carousel.min.css" />
#     <!-- Font Awesome CSS -->
#     <link href="/assets/css/font-awesome.min.css" rel="stylesheet" />
#     <!-- Custom styles for Satark template -->
#     <link href="/assets/css/style.css" rel="stylesheet" />
#     <!-- Responsive styles -->
#     <link href="/assets/css/responsive.css" rel="stylesheet">
#     <!-- SweetAlert2 CSS -->
# <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/sweetalert2@10">

# <!-- SweetAlert2 JavaScript -->
# <script src="https://cdn.jsdelivr.net/npm/sweetalert2@10"></script>

# </head>
# <body>
#     <div class="hero_area">

#         <div class="hero_bg_box">
#           <div class="bg_img_box">
#             <img src="/assets/images/hero-bg.png" height="70%" alt="">
#           </div>
#         </div>
    

#  <!-- header section strats -->
#  <header class="header_section">
#     <div class="container-fluid">
#       <nav class="navbar navbar-expand-lg custom_nav-container ">
#         <a class="navbar-brand" href="index">
#           <span>
#             <img src="/assets/images/security-3800514_640.png" alt="" height="40px" width="60px">
#             Satark
            
#           </span>
#         </a>

#         <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
#           <span class=""> </span>
#         </button>

#         <div class="collapse navbar-collapse" id="navbarSupportedContent">
#           <ul class="navbar-nav  ">
#             <li class="nav-item active">
#               <a class="nav-link" href="/">Home <span class="sr-only">(current)</span></a>
#             </li>
#             <li class="nav-item">
#               <a class="nav-link" href="about"> About</a>


#             </li>
#             <li class="nav-item">
#               <a class="nav-link" href="notification_history">History</a>
#             </li>
#           >
#             <!-- <li class="nav-item">
#               <a class="nav-link" href="#"> <i class="fa fa-user" aria-hidden="true"></i> Login</a>
#             </li>
#             <form class="form-inline">
#               <button class="btn  my-2 my-sm-0 nav_search-btn" type="submit">
#                 <i class="fa fa-search" aria-hidden="true"></i>
#               </button> -->
#             </form>
#           </ul>
#         </div>
#       </nav>
#     </div>
#   </header>
#   <body>

#         <style>
#             /* Styles for Accident Detection Form */
          
    
#             h1 {
#                 text-align: center;
#                 color: #ffffff;
#                 margin-bottom: 20px;
#             }
    
#             form {
#                 max-width: 400px;
#                 width: 100%;
#                 padding:  20px;
#                 background-color: #fff;
#                 border-radius: 8px;
#                 box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
#                 margin-left: 550px;
#             }
    
#             label {
#                 display: block;
#                 margin-bottom: 8px;
#                 color: #565656;
#             }
    
#             input {
#                 width: 100%;
#                 padding: 10px;
#                 margin-bottom: 16px;
#                 border: 1px solid #ccc;
#                 border-radius: 4px;
#                 box-sizing: border-box;
#             }
    
#             input[type="submit"] {
#                 background-color: #000000;
#                 color: #fff;
#                 cursor: pointer;
#             }
    
#             input[type="submit"]:hover {
#                 background-color: #008ae7;
#             }
    
#             p {
#                 text-align: center;
#                 margin-top: 20px;
#                 color: #0baffb;
#             }
    
#             /* Styles for Satark Website */
#             /* Add your Satark website styles here */
    
#         </style>
#         <!-- <form action="/upload" method="post">
#           <label for="video_path">Video Path:</label>
#           <input type="text" id="video_path" name="video_path" required><br>
      
#           <label for="email">Recipient Email:</label>
#           <input type="email" id="email" name="email" required><br>
      
#           <input type="submit" value="Submit">
#         </form>
#         {% if message %}
#         <p>{{ message }}</p>
#     {% endif %} -->
#     <script src="https://cdn.jsdelivr.net/npm/sweetalert2@10"></script>

#     <script>
#         // Function to display SweetAlert
#         function displaySweetAlert(message) {
#             Swal.fire({
#                 title: 'Status',
#                 text: message,
#                 icon: 'warning',
#                 confirmButtonText: 'OK',
#                 customClass: {
#                     title: 'sweet-alert-title',
#                     content: 'sweet-alert-content',
#                     confirmButton: 'sweet-alert-confirm-button'
#                 },
#                 showCancelButton: false,
#                 allowOutsideClick: false
#             });
#         }
#     </script>
# </head>
# <body>
#     <h1>Accident Detection</h1>
#     <!-- Your existing form code ... -->
#     <form action="/upload" method="post">
#         <label for="video_path">Video Path:</label>
#         <input type="text" id="video_path" name="video_path" required><br>
    
#         <!-- <label for="email">Recipient Email:</label>
#         <input type="email" id="email" name="email" required><br> -->
    
#         <input type="submit" value="Submit">
#       </form>

#       <video id="video_feed" width="640" height="480" autoplay></video>

#       <script>
#           async function startVideoPrediction() {
#               const video = document.getElementById('video_feed');
#               const videoPath = '/video_feed';
#               const model = await tf.loadLayersModel('path/to/your/model.json');  // Replace with the actual path
  
#               const cap = await cv.VideoCapture.createVideoCapture(videoPath);
  
#               async function processFrame() {
#                   const frame = new cv.Mat(video.height, video.width, cv.CV_8UC3);
#                   cap.read(frame);
  
#                   const img = new cv.Mat();
#                   cv.resize(frame, img, new cv.Size(250, 250));
#                   const imgArray = image.img_to_array(img);
#                   const imgTensor = tf.tensor(imgArray).expandDims();
  
#                   const predictions = model.predict(imgTensor);
#                   const predLabel = predictions.argMax().dataSync()[0] === 1 ? 'Accident' : 'Non Accident';
  
#                   cv.putText(frame, `Prediction: ${predLabel}`, { x: 10, y: 30 }, cv.FONT_HERSHEY_SIMPLEX, 1, [0, 255, 0], 2);
#                   cv.imshow('Video Prediction', frame);
  
#                   requestAnimationFrame(processFrame);
#               }
  
#               processFrame();
#           }
  
#           startVideoPrediction();
#       </script>
#     {% if message %}
#         <!-- Display SweetAlert when message is present -->
#         <script>
#             displaySweetAlert("{{ message }}");
#         </script>
#     {% endif %}
   
# </body>
# </html>







# imp imp imp
# from flask import Flask, render_template, request
# import cv2
# import numpy as np
# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# from email.mime.image import MIMEImage
# from email.mime.base import MIMEBase
# from email import encoders
# from tensorflow.keras.preprocessing import image
# import tensorflow as tf
# from tensorflow import keras
# from flask_sqlalchemy import SQLAlchemy
# from datetime import datetime, timedelta
# from pytz import timezone

# app = Flask(__name__, static_folder='assets', template_folder='templates')
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notifications.db'  # Use SQLite for simplicity
# db = SQLAlchemy(app)

# # Notification model to store records
# class Notification(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     sent_time = db.Column(db.DateTime, default=datetime.utcnow)
#     content = db.Column(db.Text)

# # Load the trained models
# accident_model = tf.keras.models.load_model('accidents.h5')  # Replace with the actual path to your saved accident detection model
# # anomaly_model = keras.models.load_model('YOUR_MODEL_PATH')  # Replace with the actual path to your anomaly detection model

# # Set the image dimensions (assuming the same as used during training)
# img_height = 250
# img_width = 250

# # Define class names (replace with your actual class names)
# class_names = ["Non Accident", "Accident"]

# receiver_email = 'ambika.sanap@vit.edu.in'  # Receiver email address

# # Assuming your server is running in a different timezone (e.g., UTC)
# server_timezone = timezone('UTC')
# indian_timezone = timezone('Asia/Kolkata')

# @app.route("/<a>")
# def k1(a):
#     t = a + ".html"
#     return render_template(t)

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/upload', methods=['POST'])
# def upload():
#     video_path = request.form['video_path']

#     # Process the video for accident detection and anomaly detection
#     notify = process_video(video_path)

#     # Display SweetAlert notification
#     display_sweetalert(notify)

#     return render_template('records.html', message=notify)

# def process_video(video_path):
#     cap = cv2.VideoCapture(video_path)

#     overall_accident_score = 0
#     overall_anomaly_score = 0
#     frame_count = 0

#     while cap.isOpened():
#         ret, frame = cap.read()

#         if not ret:
#             break

#         # Preprocess the frame for accident model prediction
#         img_accident = cv2.resize(frame, (img_height, img_width))
#         img_array_accident = image.img_to_array(img_accident)
#         img_array_accident = np.expand_dims(img_array_accident, axis=0)
#         img_array_accident /= 255.0  # Normalize pixel values

#         # Make predictions for accident detection
#         predictions_accident = accident_model.predict(img_array_accident)
#         accident_score = predictions_accident[0, class_names.index('Accident')]

       

#         # Accumulate scores for each frame
#         overall_accident_score += accident_score
#         frame_count += 1

#         # Check for accident and anomaly and send notification
#         if frame_count > 10:  # Send notification after processing 10 frames
#             avg_accident_score = overall_accident_score / frame_count
            

#             if avg_accident_score > 0.5 :
#                 # Output notification to console
#                 print('Notification: Alert !!  Accident  detected')

#                 # Save record to the database
#                 save_notification_record('Accident Detected', video_path)

#                 # Send email notification with structured content
#                 send_notification(receiver_email, 'Alert !! Urgent !!', 'Accident Detected',
#                                   'An accident has been detected in the video. Immediate attention is required.'
#                                   'Please take the necessary actions to ensure safety. \n\n'
#                                   'Video: ' + video_path)  # Include video path in the email
#                 cap.release()
#                 return 'Notification sent: Alert !!  Accident  detected'

#     cap.release()
#     return 'No accident detected'



# def save_notification_record(content, additional_info):
#     # Save record to the database
#     ist_time = datetime.now(server_timezone).astimezone(indian_timezone)
#     notification = Notification(content=f'{content} - {additional_info}', sent_time=ist_time)
#     db.session.add(notification)
#     db.session.commit()

# def send_notification(receiver_email, subject, body, additional_info):
#     # Replace these with your Gmail credentials
#     sender_email = 'aksanap2002@gmail.com'  # Your Gmail email address
#     sender_password = 'jinq bdcg aolb xeik'  # Your Gmail password

#     msg = MIMEMultipart()
#     msg['From'] = sender_email
#     msg['To'] = receiver_email
#     msg['Subject'] = f'🚨 {subject}'  # Adding an alert symbol to the subject

#     # Structured email content
#     email_content = f'''
#     <html>
#         <body>
#             <p>Dear User,</p>
#             <p>🚨 {body}</p>  
#             <p>{additional_info}</p>
#             <p>Stay Safe,</p>
#             <p>Satark</p>
#         </body>
#     </html>
#     '''

#     msg.attach(MIMEText(email_content, 'html'))

#     # Save the current time in IST
#     ist_time = datetime.now(server_timezone).astimezone(indian_timezone)
    
#     # Save record to the database with IST time
#     save_notification_record('Email Sent', ist_time)

#     server = smtplib.SMTP('smtp.gmail.com', 587)
#     server.starttls()
#     server.login(sender_email, sender_password)

#     text = msg.as_string()
#     server.sendmail(sender_email, receiver_email, text)

#     server.quit()

# def display_sweetalert(message):
#     script = f'''
#         Swal.fire({{
#             title: 'Status',
#             text: '{message}',
#             icon: 'error',
#             confirmButtonText: 'OK',
#             customClass: {{
#                 title: 'sweet-alert-title',
#                 content: 'sweet-alert-content',
#                 confirmButton: 'sweet-alert-confirm-button'
#             }},
#             showCancelButton: false,
#             allowOutsideClick: false
#         }});
#     '''
#     return script

# # Notification history route
# @app.route('/notification_history')
# def notification_history():
#     # Fetch all notification records from the database
#     notifications = Notification.query.all()

#     return render_template('notification_history.html', notifications=notifications)

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()  # Create the database tables

#     app.run(debug=True)
