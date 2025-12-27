import os
import sys
import grpc

# Add proto path
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'courses', 'proto'))

from courses.proto import courses_pb2, courses_pb2_grpc

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = courses_pb2_grpc.CourseServiceStub(channel)

        # 1. Add a free course
        print("--- Adding Free Course ---")
        response = stub.AddCourse(courses_pb2.AddCourseRequest(
            title="Introduction to gRPC (Free)",
            description="Learn gRPC basics for free.",
            is_free=True,
            price=0.0,
            download_url="http://example.com/grpc-intro.zip"
        ))
        print(f"Added: {response.title} (ID: {response.id})")

        # 2. Add a paid course
        print("\n--- Adding Paid Course ---")
        response = stub.AddCourse(courses_pb2.AddCourseRequest(
            title="Advanced Microservices (Paid)",
            description="Master distributed systems.",
            is_free=False,
            price=49.99,
            download_url="http://example.com/advanced-micro.zip"
        ))
        print(f"Added: {response.title} (ID: {response.id})")

        # 3. List courses
        print("\n--- Listing All Courses ---")
        course_list = stub.ListCourses(courses_pb2.Empty())
        for course in course_list.courses:
            status = "Free" if course.is_free else f"Paid (${course.price})"
            print(f"- {course.title} [{status}]")
            if course.is_free:
                print(f"  URL: {course.download_url}")
            else:
                print(f"  Redirect to Payment: {course.payment_redirect_url}")

if __name__ == '__main__':
    run()
