import  django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cinema.settings')
django.setup()

from movies.models import Genre, Director, Movie, Review
from django.db.models import Count, Avg, Min, Max, Q, F


movies = Movie.objects.all()

titles = Movie.objects.values_list("title", flat=True)
print(list(titles))


top_movies = Movie.objects.filter(rating__gte=8.5).order_by("-rating")
for m in top_movies:
    print(m.title, m.rating)


result = Movie.objects.filter(
    Q(title__icontains="Blade") | Q(title__icontains="Dark")
)
print(result)


nolan_films = Movie.objects.filter(director__last_name="Nolan")
print(nolan_films)


sci_fi = Movie.objects.filter(year__gt=2015).order_by("year")
print(sci_fi)


not_dc = Movie.objects.exclude(
    Q(genre__name="Drama") | Q(genre__name="Comedy")
)
for m in not_dc:
    print(m.title, "-", m.genre.name if m.genre else "без жанру")


rating = Movie.objects.order_by("rating")
page1 = rating[:4]
page2 = rating[4:8]
print(page1, "\n", page2)


genres = Genre.objects.annotate(
    movie_count=Count("movie")
).order_by("-movie_count")

for g in genres:
    print(g.name, ":", g.movie_count)


total_avg = Movie.objects.aggregate(avg=Avg("rating"))
print("Середнiй рейтинг:", total_avg["avg"])


directors = Director.objects.annotate(
    avg_rating=Avg("movie__rating")
).values("last_name", "avg_rating").order_by("-avg_rating")

for d in directors:
    print(d["last_name"], ":", d["avg_rating"])


no_reviews1 = Movie.objects.filter(review__isnull=True)

no_reviews2 = Movie.objects.annotate(
    review_count=Count("review")
).filter(review_count=0)

print(no_reviews1)

list(no_reviews1) == list(no_reviews2)


updated_count = Movie.objects.filter(rating__lt=7.8).update(is_public=False)
print(f"Оновлено: {updated_count} фiльмiв")


result = Movie.objects.filter(
    director__last_name="Tarantino"
).update(rating=F("rating") + 0.2)

print(result)


inception = Movie.objects.get(title="Inception")

reviews = inception.review_set.all()
for r in reviews:
    print(r.score, ":", r.text)


avg_score = inception.review_set.aggregate(avg=Avg("score"))
print("Середня оцiнка:", avg_score["avg"])


best_director = Director.objects.annotate(
    avg_rating=Avg("movie__rating")
).order_by("-avg_rating").first()

print(best_director.first_name,
      best_director.last_name,
      ":",
      best_director.avg_rating)


top_reviewed = Movie.objects.annotate(
    review_count=Count("review")
).order_by("-review_count")[:3]

for movie in top_reviewed:
    print(movie.title, ":", movie.review_count)

print(top_reviewed)


