import os
import django
import grpc
from concurrent import futures
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'courses', 'proto'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sara_project.settings')
django.setup()

from courses.models import Course
from courses.proto import courses_pb2, courses_pb2_grpc

class CourseService(courses_pb2_grpc.CourseServiceServicer):
    def AddCourse(self, request, context):
        course = Course.objects.create(
            title=request.title,
            description=request.description,
            is_free=request.is_free,
            price=request.price,
            download_url=request.download_url
        )
        return courses_pb2.CourseResponse(
            id=course.id,
            title=course.title,
            description=course.description,
            is_free=course.is_free,
            price=float(course.price),
            download_url=course.download_url
        )

    def ListCourses(self, request, context):
        courses = Course.objects.all()
        response = courses_pb2.CourseListResponse()
        for c in courses:
            response.courses.append(
                courses_pb2.CourseResponse(
                    id=c.id,
                    title=c.title,
                    description=c.description,
                    is_free=c.is_free,
                    price=float(c.price),
                    download_url=c.download_url if c.is_free else "",
                    payment_redirect_url="http://localhost:50052/pay" if not c.is_free else ""
                )
            )
        return response

    def GetCourse(self, request, context):
        try:
            c = Course.objects.get(id=request.id)
            return courses_pb2.CourseResponse(
                id=c.id,
                title=c.title,
                description=c.description,
                is_free=c.is_free,
                price=float(c.price),
                download_url=c.download_url if c.is_free else "",
                payment_redirect_url="http://localhost:50052/pay" if not c.is_free else ""
            )
        except Course.DoesNotExist:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Course not found')
            return courses_pb2.CourseResponse()

    def UpdateCourse(self, request, context):
        try:
            course = Course.objects.get(id=request.id)
            course.title = request.title
            course.description = request.description
            course.is_free = request.is_free
            course.price = request.price
            course.download_url = request.download_url
            course.save()
            return courses_pb2.CourseResponse(
                id=course.id,
                title=course.title,
                description=course.description,
                is_free=course.is_free,
                price=float(course.price),
                download_url=course.download_url
            )
        except Course.DoesNotExist:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Course not found')
            return courses_pb2.CourseResponse()

    def DeleteCourse(self, request, context):
        try:
            course = Course.objects.get(id=request.id)
            course.delete()
            return courses_pb2.DeleteResponse(success=True, message="Course deleted successfully")
        except Course.DoesNotExist:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details('Course not found')
            return courses_pb2.DeleteResponse(success=False, message="Course not found")

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    courses_pb2_grpc.add_CourseServiceServicer_to_server(CourseService(), server)
    server.add_insecure_port('[::]:50051')
    print("Course gRPC Server starting on port 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
