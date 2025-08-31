# from flask import Flask, render_template, request, Response, redirect, jsonify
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
# from flask_sqlalchemy import SQLAlchemy
# from datetime import datetime, timedelta
# from pytz import timezone
# from threading import Thread

# app = Flask(__name__, static_folder='assets', template_folder='templates')
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notifications.db'
# db = SQLAlchemy(app)

# class Notification(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     sent_time = db.Column(db.DateTime, default=datetime.utcnow)
#     content = db.Column(db.Text)

# accident_model = tf.keras.models.load_model('accidents.h5')
# fighting_model = tf.keras.models.load_model('convlstm_model_.h5')
# img_height = 250
# img_width = 250
# accident_class_names = ["Non Accident", "Accident"]
# fighting_class_names = ["Abuse", "Fighting"]
# receiver_email = 'ambika.sanap@vit.edu.in'
# server_timezone = timezone('UTC')
# indian_timezone = timezone('Asia/Kolkata')

# @app.route('/favicon.ico')
# def favicon():
#     return app.send_static_file('favicon.ico')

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
#     detection_option = request.form['detection_option']

#     if detection_option == 'accident':
#         return Response(process_accident_video(video_path), mimetype='multipart/x-mixed-replace; boundary=frame')
#     elif detection_option == 'violence':
#         return Response(process_fighting_video(video_path), mimetype='multipart/x-mixed-replace; boundary=frame')
#     else:
#         return "Invalid detection option"

# def process_accident_video(video_path):
#     cap = cv2.VideoCapture(video_path)

#     overall_accident_score = 0
#     frame_count = 0
#     notification_message = None

#     while cap.isOpened():
#         ret, frame = cap.read()

#         if not ret:
#             break

#         img_accident = cv2.resize(frame, (img_height, img_width))
#         img_array_accident = image.img_to_array(img_accident)
#         img_array_accident = np.expand_dims(img_array_accident, axis=0)
#         img_array_accident /= 255.0

#         predictions_accident = accident_model.predict(img_array_accident)
#         accident_score = predictions_accident[0, accident_class_names.index('Accident')]

#         overall_accident_score += accident_score
#         frame_count += 1

#         if frame_count > 10:
#             avg_accident_score = overall_accident_score / frame_count

#             if avg_accident_score > 0.5:
#                 notification_message = 'Notification sent: Alert !!  Accident detected'
#                 save_notification_record('Accident Detected', video_path)
#                 send_notification(receiver_email, 'Alert !! Urgent !!', 'Accident Detected',
#                                   'An accident has been detected in the video. Immediate attention is required.'
#                                   'Please take the necessary actions to ensure safety. \n\n'
#                                   'Video: ' + video_path)
#                 Thread(target=display_sweetalert, args=('Accident Detected',)).start()
#                 break

#         (flag, encodedImage) = cv2.imencode(".jpg", frame)
#         if not flag:
#             continue
#         yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + bytearray(encodedImage) + b'\r\n')

#     cap.release()

#     if notification_message:
#         return jsonify({'play_video': True})
#     else:
#         return 'No accident detected'


# def display_sweetalert(message):
#     script = f'''
#         Swal.fire({{
#             title: 'Status',
#             text: '{message}',
#             icon: 'warning',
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

# def process_fighting_video(video_path):
#     # Similar to process_accident_video
#     pass

# def save_notification_record(content, additional_info):
#     ist_time = datetime.now(server_timezone).astimezone(indian_timezone)
#     notification = Notification(content=f'{content} - {additional_info}', sent_time=ist_time)
#     with app.app_context():
#         db.session.add(notification)
#         db.session.commit()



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

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()

#     app.run(debug=True)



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
# fighting_model = tf.keras.models.load_model('convlstm_model_.h5')  # Replace with the actual path to your saved fighting detection model

# # Set the image dimensions (assuming the same as used during training)
# img_height = 250
# img_width = 250

# # Define class names (replace with your actual class names)
# accident_class_names = ["Non Accident", "Accident"]
# fighting_class_names = ["Abuse", "Fighting"]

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
#     detection_option = request.form['detection_option']

#     if detection_option == 'accident':
#         # Process the video for accident detection
#         notify = process_accident_video(video_path)
#     elif detection_option == 'violence':
#         # Process the video for fighting detection
#         notify = process_fighting_video(video_path)
#     else:
#         return "Invalid detection option"

#     # Display SweetAlert notification
#     display_sweetalert(notify)

#     return render_template('records.html', message=notify)

# def process_accident_video(video_path):
#     cap = cv2.VideoCapture(video_path)

#     overall_accident_score = 0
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
#         accident_score = predictions_accident[0, accident_class_names.index('Accident')]

#         # Accumulate scores for each frame
#         overall_accident_score += accident_score
#         frame_count += 1

#         # Check for accident and send notification
#         if frame_count > 8:  # Send notification after processing 10 frames
#             avg_accident_score = overall_accident_score / frame_count

#             if avg_accident_score > 0.5:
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

# def frames_extraction(video_path, sequence_length=20, image_height=64, image_width=64):
#     '''
#     This function will extract the required frames from a video after resizing and normalizing them.
#     Args:
#         video_path: The path of the video in the disk, whose frames are to be extracted.
#         sequence_length: The number of frames of a video that will be fed to the model as one sequence.
#         image_height: Height to which each video frame will be resized.
#         image_width: Width to which each video frame will be resized.
#     Returns:
#         frames_list: A list containing the resized and normalized frames of the video.
#     '''

#     # Declare a list to store video frames.
#     frames_list = []

#     # Read the Video File using the VideoCapture object.
#     video_reader = cv2.VideoCapture(video_path)

#     # Get the total number of frames in the video.
#     video_frames_count = int(video_reader.get(cv2.CAP_PROP_FRAME_COUNT))

#     # Calculate the interval after which frames will be added to the list.
#     skip_frames_window = max(int(video_frames_count / sequence_length), 1)

#     # Iterate through the Video Frames.
#     for frame_counter in range(sequence_length):

#         # Set the current frame position of the video.
#         video_reader.set(cv2.CAP_PROP_POS_FRAMES, frame_counter * skip_frames_window)

#         # Reading the frame from the video.
#         success, frame = video_reader.read()

#         # Check if Video frame is not successfully read then break the loop
#         if not success:
#             break

#         # Resize the Frame to fixed height and width.
#         resized_frame = cv2.resize(frame, (image_height, image_width))

#         # Normalize the resized frame by dividing it with 255 so that each pixel value then lies between 0 and 1
#         normalized_frame = resized_frame / 255

#         # Append the normalized frame into the frames list
#         frames_list.append(normalized_frame)

#     # Release the VideoCapture object.
#     video_reader.release()

#     # Return the frames list.
#     return frames_list

# def process_fighting_video(video_path):
#     # Extract frames from the video
#     frames = frames_extraction(video_path, sequence_length=20, image_height=64, image_width=64)

#     # Ensure that the number of frames matches the SEQUENCE_LENGTH
#     if len(frames) != 20:
#         return 'Skipping video: {}. Insufficient frames.'.format(video_path)

#     # Convert the frames to numpy array and add batch dimension
#     frames = np.expand_dims(frames, axis=0)

#     # Make predictions
#     predictions = fighting_model.predict(frames)

#     # Get the predicted class index
#     predicted_class_index = np.argmax(predictions)

#     # Map the predicted class index to the actual class name
#     predicted_class_name = fighting_class_names[predicted_class_index]

#     # Check for fighting or abuse and send notification
#     if predicted_class_name in ['Fighting', 'Abuse']:
#         # Output notification to console
#         print(f'Notification: Alert !! {predicted_class_name} detected')

#         # Save record to the database
#         save_notification_record(f'{predicted_class_name} Detected', video_path)

#         # Send email notification with structured content
#         send_notification(receiver_email, 'Alert !! Urgent !!', f'{predicted_class_name} Detected',
#                           f'{predicted_class_name} has been detected in the video. Immediate attention is required.'
#                           'Please take the necessary actions to ensure safety. \n\n'
#                           'Video: ' + video_path)  # Include video path in the email

#         return f'Notification sent: Alert !! {predicted_class_name} detected'
#     else:
#         return 'No fighting or abuse detected'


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
#             icon: 'warning',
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












# from flask import Flask, render_template, request, Response, redirect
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
# import vlc
# import asyncio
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
# fighting_model = tf.keras.models.load_model('voilence_model.h5')  # Replace with the actual path to your saved fighting detection model

# # Set the image dimensions (assuming the same as used during training)
# img_height = 250
# img_width = 250

# # Define class names (replace with your actual class names)
# accident_class_names = ["Non Accident", "Accident"]
# fighting_class_names = ["Abuse", "Fighting"]

# receiver_email = 'ambika.sanap@vit.edu.in'  # Receiver email address

# # Assuming your server is running in a different timezone (e.g., UTC)
# server_timezone = timezone('UTC')
# indian_timezone = timezone('Asia/Kolkata')

# # Disable the favicon route
# @app.route('/favicon.ico')
# def favicon():
#     return app.send_static_file('favicon.ico')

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
#     detection_option = request.form['detection_option']

#     if detection_option == 'accident':
#         return Response(process_accident_video(video_path), mimetype='multipart/x-mixed-replace; boundary=frame')
#     elif detection_option == 'violence':
#         return Response(process_fighting_video(video_path), mimetype='multipart/x-mixed-replace; boundary=frame')
#     else:
#         return "Invalid detection option"

# async def start_alarm():
#     p.play()

# def process_accident_video(video_path):
#     cap = cv2.VideoCapture(video_path)

#     overall_accident_score = 0
#     frame_count = 0
#     notification_message = None

#     with app.app_context():  # Ensure database access within Flask application context
#         while cap.isOpened():
#             ret, frame = cap.read()

#             if not ret:
#                 break

#             # Preprocess the frame for accident model prediction
#             img_accident = cv2.resize(frame, (img_height, img_width))
#             img_array_accident = image.img_to_array(img_accident)
#             img_array_accident = np.expand_dims(img_array_accident, axis=0)
#             img_array_accident /= 255.0  # Normalize pixel values

#             # Make predictions for accident detection
#             predictions_accident = accident_model.predict(img_array_accident)
#             accident_score = predictions_accident[0, accident_class_names.index('Accident')]

#             # Accumulate scores for each frame
#             overall_accident_score += accident_score
#             frame_count += 1

#             # Check for accident and send notification
#             if frame_count > 10:  # Send notification after processing 10 frames
#                 avg_accident_score = overall_accident_score / frame_count

#                 if avg_accident_score > 0.5:
#                     notification_message = 'Notification sent: Alert !!  Accident  detected'
#                     asyncio.run(save_notification_record('Accident Detected', video_path))
#                     asyncio.run(send_notification(receiver_email, 'Alert !! Urgent !!', 'Accident Detected',
#                                       'An accident has been detected in the video. Immediate attention is required.'
#                                       'Please take the necessary actions to ensure safety. \n\n'
#                                       'Video: ' + video_path))
#                     break

#             # Encode the frame as JPEG and yield it
#             (flag, encodedImage) = cv2.imencode(".jpg", frame)
#             if not flag:
#                 continue
#             yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + bytearray(encodedImage) + b'\r\n')

#     # Release the video capture object
#     cap.release()

#     # Return a message if no accident is detected
#     if notification_message:
#         return notification_message
#     else:
#         return 'No accident detected'

# from collections import deque
# violence_model = tf.keras.models.load_model('voilence_model.h5')
# violence_class_names = ["NonViolence", "Violence"]
# p = vlc.MediaPlayer("alarm.mp3")
# p.stop()
# def process_fighting_video(video_path):
#     cap = cv2.VideoCapture(video_path)
#     frame_count=0
#     overall_violence_score=0
#     past_time=0
#     with app.app_context():  # Ensure access to the Flask application context
#         window_size = 16  # Number of frames to consider
#         frame_buffer = deque(maxlen=window_size)  # Buffer to store frames
        
#         while True:
#             ret, frame = cap.read()
#             if not ret:
#                 break
            
#             # Preprocess the frame
#             img = cv2.resize(frame, (64, 64))
#             img_array = image.img_to_array(img)
#             img_array = np.expand_dims(img_array, axis=0)
#             img_array /= 255.0
            
#             # Add the preprocessed frame to the buffer
#             frame_buffer.append(img_array)

#             # Once the buffer is filled with enough frames, make predictions
#             if len(frame_buffer) == window_size:
#                 # Concatenate frames along the time axis
#                 input_frames = np.concatenate(frame_buffer, axis=0)
                
#                 # Make predictions
#                 predictions = violence_model.predict(np.expand_dims(input_frames, axis=0))
#                 pred_label = violence_class_names[np.argmax(predictions[0])]
#                 overall_violence_score+=predictions[0][1]
#                 # print(overall_violence_score)
#                 frame_count+=1
#                 # print("Frame_count= "+str(frame_count))
#                 if frame_count > 10:
#                     avg_violence_score = overall_violence_score / frame_count
#                     # print("Frame: "+str(frame_count)+" score: "+str(avg_violence_score))
#                     if(avg_violence_score>0.5):
#                         cur_time=datetime.now(server_timezone).astimezone(indian_timezone)
#                         # print("Diff= "+str((cur_time-past_time).total_seconds()))
#                         if(past_time==0 or (cur_time-past_time).total_seconds()>60):
#                             notification_message = 'Notification sent: Alert !!  Violence  detected'
#                             # print(notification_message)  # Print notification message to terminal
                            
#                             asyncio.run(start_alarm())
#                             asyncio.run(save_notification_record('Violence Detected', 'Live Stream'))
#                             asyncio.run(send_notification(receiver_email, 'Alert !! Urgent !!', 'Violence Detected',
#                                             'Violence has been detected in the live stream. Immediate attention is required.'
#                                             'Please take the necessary actions to ensure safety.'))
#                             past_time=cur_time
#                             # print("Email sent ")
#                 # print(pred_label)
#                 # print(predictions)

#                 # Overlay prediction label on the frame
#                 cv2.putText(frame, f'{pred_label}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
#             # Encode the frame in JPEG format
#             ret, buffer = cv2.imencode('.jpg', frame)
#             frame_bytes = buffer.tobytes()
#             yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')



# async def save_notification_record(content, additional_info):
#     # Save record to the database
#     ist_time = datetime.now(server_timezone).astimezone(indian_timezone)
#     notification = Notification(content=f'{content} - {additional_info}', sent_time=ist_time)
#     db.session.add(notification)
#     db.session.commit()

# async def send_notification(receiver_email, subject, body, additional_info):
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
#             icon: 'warning',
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

















from flask import Flask, render_template, request, Response, redirect
import cv2
import numpy as np
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from email.mime.base import MIMEBase
from email import encoders
from tensorflow.keras.preprocessing import image
import tensorflow as tf
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
from pytz import timezone
import os
# import pafy
import math
import random
import threading  # For asynchronous email sending
import time
import pygame  # Alternative for playsound
import winsound

pygame.mixer.init()

app = Flask(__name__, static_folder='assets', template_folder='templates')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notifications.db'  # Use SQLite for simplicity
db = SQLAlchemy(app)

# Assuming your server is running in a different timezone (e.g., UTC)
server_timezone = timezone('UTC')
indian_timezone = timezone('Asia/Kolkata')


# Notification model to store records
class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sent_time = db.Column(db.DateTime, default=datetime.utcnow)
    content = db.Column(db.Text)

# Load the trained models
# accident_model = tf.keras.models.load_model('new_accident_model_20april.h5')  # Replace with the actual path to your saved accident detection model
accident_model = tf.keras.models.load_model('accidents.h5') 
fighting_model = tf.keras.models.load_model('voilence_model.h5')  # Replace with the actual path to your saved fighting detection model

# Image and sequence dimensions
img_height = 250
img_width = 250
IMAGE_HEIGHT = 64
IMAGE_WIDTH = 64
SEQUENCE_LENGTH = 16

# Class names for predictions
accident_class_names = ["Non Accident", "Accident"]
fighting_class_names = ["NonViolence", "Violence"]

receiver_email = 'ambika.sanap@vit.edu.in'  # Receiver email address
pygame.mixer.music.stop()
pygame.mixer.music.unload()
# Alert sound
alert_sound = "alarm.mp3"

# Thresholds for consecutive detections
ACCIDENT_DETECTION_THRESHOLD = 12
VIOLENCE_DETECTION_THRESHOLD = 5

@app.route("/<a>")
def k1(a):
    print("hello")
    t = a + ".html"
    return render_template(t)

# Function to send notification asynchronously
def send_email_notification(subject, body, additional_info):
    # Replace these with your Gmail credentials
    sender_email = 'aksanap2002@gmail.com'
    sender_password = 'jinq bdcg aolb xeik'

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = f'🚨 {subject}'  # Adding an alert symbol to the subject

    email_content = f'''
    <html>
        <body>
            <p>Dear User,</p>
            <p>🚨 {body}</p>  
            <p>{additional_info}</p>
            <p>Stay Safe,</p>
            <p>Satark</p>
        </body>
    </html>
    '''

    msg.attach(MIMEText(email_content, 'html'))

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender_email, sender_password)

    text = msg.as_string()
    server.sendmail(sender_email, receiver_email, text)

    server.quit()


# sound.stop()
  # Keep alarm playing for 2 seconds

# Process video for accident detection
def process_accident_video(video_path):
    cap = cv2.VideoCapture(video_path)
    consecutive_accident_frames = 0
    detection_triggered = False
    sound = pygame.mixer.music.load("alarm.mp3")
    # Function to play alarm sound
    past_time=0

    with app.app_context():  # Ensure application context
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # Process the video frame
            img_accident = cv2.resize(frame, (img_height, img_width))
            img_array_accident = image.img_to_array(img_accident)
            img_array_accident = np.expand_dims(img_array_accident, axis=0)
            img_array_accident /= 255.0

            predictions_accident = accident_model.predict(img_array_accident)
            pred_label = accident_class_names[np.argmax(predictions_accident[0])]
            accident_score = predictions_accident[0, accident_class_names.index("Accident")]

            cv2.putText(frame, f'Prediction: {pred_label}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # Check for accidents and trigger the alarm
            if pred_label == "Accident":
                consecutive_accident_frames += 1
            else:
                consecutive_accident_frames = 0

            if consecutive_accident_frames >= ACCIDENT_DETECTION_THRESHOLD:
                detection_triggered = True
                cur_time=datetime.now(server_timezone).astimezone(indian_timezone)
                        # print("Diff= "+str((cur_time-past_time).total_seconds()))
                if(past_time==0 or (cur_time-past_time).total_seconds()>4):
                    # sound.stop()
                    pygame.mixer.music.play()
                    # sound.play()
                    # time.sleep(1)
                    past_time=cur_time
                    # Play the alarm using pygame (or winsound as alternative)
                    # Start asynchronous email sending
                    threading.Thread(
                        target=send_email_notification,
                        args=("Accident Detected", "An accident has been detected.", f"Video path: {video_path}"),
                    ).start()

                    # Save notification to the database
                    save_notification_record("Accident Detected", f"Video path: {video_path}")
                    past_time=cur_time
                    print("Email sent ")
               

            # Encode and yield the frame
            flag, encodedImage = cv2.imencode(".jpg", frame)
            if flag:
                yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + bytearray(encodedImage) + b'\r\n')

    cap.release()  # Ensure video capture is released

def predict_violence(video_path):
    cap = cv2.VideoCapture(video_path)
    frame_sequence = []
    consecutive_violence_frames = 0
    sound = pygame.mixer.music.load("alarm.mp3")
    detection_triggered = False
    past_time=0

    with app.app_context():
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # Preprocess the frame and add it to the sequence
            preprocessed_frame = preprocess_frame(frame)
            frame_sequence.append(preprocessed_frame)

            if len(frame_sequence) == 16:  # Assuming 16 frames for the sequence
                sequence_array = np.array([frame_sequence])
                violence_score = fighting_model.predict(sequence_array)[0][1]
                violence_label = "Violence" if violence_score > 0.8 else "NonViolence"

                cv2.putText(frame, f"Violence: {violence_label}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

                # Check for violence and trigger alarm
                if violence_label == "Violence":
                    consecutive_violence_frames += 1
                else:
                    consecutive_violence_frames = 0

                if consecutive_violence_frames >= VIOLENCE_DETECTION_THRESHOLD:
                    cur_time=datetime.now(server_timezone).astimezone(indian_timezone)
                    detection_triggered = True
                    if(past_time==0 or (cur_time-past_time).total_seconds()>4):
                        pygame.mixer.music.play()
                        # sound.play()
                        # time.sleep(1)
                        past_time=cur_time
                        # Play the alarm

                        # Send email asynchronously
                        threading.Thread(
                            target=send_email_notification,
                            args=("Violence Detected", "Violence has been detected.", f"Video path: {video_path}")
                        ).start()

                        # Save to database
                        save_notification_record("Violence Detected", f"Video path: {video_path}")
                        past_time=cur_time
                        print("Email sent ")

                frame_sequence.pop(0)  # Remove the oldest frame from the sequence

            # Encode and yield the frame for streaming
            _, encoded_image = cv2.imencode(".jpg", frame)
            frame_data = encoded_image.tobytes()

            yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + frame_data + b'\r\n')

    cap.release()  # Ensure capture is released

# Preprocess a frame for violence prediction
def preprocess_frame(frame):
    resized_frame = cv2.resize(frame, (IMAGE_HEIGHT, IMAGE_WIDTH))
    return resized_frame / 255.0

# Save notification record to the database
def save_notification_record(content, additional_info):
    ist_time = datetime.now(timezone('UTC')).astimezone(timezone('Asia/Kolkata'))
    notification = Notification(content=f'{content} - {additional_info}', sent_time=ist_time)
    db.session.add(notification)
    db.session.commit()

# Flask routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    video_path = request.form['video_path']
    detection_option = request.form['detection_option']

    if detection_option == 'accident':
        return Response(process_accident_video(video_path), mimetype='multipart/x-mixed-replace; boundary=frame')
    elif detection_option == 'violence':
        return Response(predict_violence(video_path), mimetype='multipart/x-mixed-replace; boundary=frame')
    else:
        return "Invalid detection option"

@app.route('/notification_history')
def notification_history():
    notifications = Notification.query.all()
    return render_template('notification_history.html', notifications=notifications)

if __name__ == '_main_':
    with app.app_context():
        db.create_all()  # Create the database tables

    app.run(debug=True)