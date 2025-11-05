class BulkProductUpdate(APIView):
    def put(self, request):
        updated_objects = []
        for item in request.data:
            obj = Product.objects.get(id=item['id'])
            serializer = ProductSerializer(obj, data=item, partial=True)
            if serializer.is_valid():
                serializer.save()
                updated_objects.append(serializer.data)
        return Response({"message": "Products updated successfully!", "data": updated_objects})
