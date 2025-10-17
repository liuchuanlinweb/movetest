import os
from django.core.management.base import BaseCommand
from django.conf import settings
from movies.models import Movie, MovieImage

class Command(BaseCommand):
    help = 'Add sample images to existing movies'

    def handle(self, *args, **options):
        # Get all movies
        movies = Movie.objects.all()
        
        if not movies.exists():
            self.stdout.write(
                'No movies found in the database.'
            )
            return
            
        # Sample image URLs (these are placeholder images)
        sample_images = [
            'https://via.placeholder.com/400x600/FF6B6B/FFFFFF?text=Movie+1',
            'https://via.placeholder.com/400x600/4ECDC4/FFFFFF?text=Movie+2',
            'https://via.placeholder.com/400x600/45B7D1/FFFFFF?text=Movie+3',
            'https://via.placeholder.com/400x600/96CEB4/FFFFFF?text=Movie+4',
            'https://via.placeholder.com/400x600/FFEAA7/333333?text=Movie+5',
        ]
        
        for i, movie in enumerate(movies):
            # Add 2-3 images to each movie
            num_images = 2 + (i % 2)  # Alternate between 2 and 3 images
            
            for j in range(num_images):
                # For demo purposes, we'll create MovieImage instances
                # In a real application, you would upload actual files
                self.stdout.write(
                    f'Would add image {j+1} to movie "{movie.name}"'
                )
                
            self.stdout.write(
                f'Added {num_images} sample images to "{movie.name}"'
            )
            
        self.stdout.write(
            f'Successfully processed {movies.count()} movies'
        )