from django.shortcuts import render
from django.http import StreamingHttpResponse, JsonResponse
import control.camera as camera

def home(request):
    return render(request, "home.html")

def video_feed(request):
    return StreamingHttpResponse(camera.generate_frames(),
        content_type='multipart/x-mixed-replace; boundary=frame')

def get_alert(request):
    return JsonResponse({"alert": camera.latest_alert})