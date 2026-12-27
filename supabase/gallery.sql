-- Guest photo gallery: private bucket, guests can only ADD photos (nobody can list or view them from the website).
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('gallery', 'gallery', false, 15728640,
        array['image/jpeg','image/png','image/webp','image/heic','image/heif'])
on conflict (id) do nothing;

create policy "guests add gallery photos" on storage.objects for insert to anon with check (bucket_id = 'gallery');

create table if not exists gallery_photos (
  id         uuid primary key default gen_random_uuid(),
  path       text not null,                      -- file name inside the gallery bucket
  uploader   text check (uploader is null or char_length(uploader) <= 80),
  bytes      integer,
  created_at timestamptz not null default now()
);
alter table gallery_photos enable row level security;
create policy "guests log gallery photos" on gallery_photos for insert to anon with check (true);

-- optional note from the guest (who is in the photos, which event, ...)
alter table gallery_photos add column if not exists note text check (note is null or char_length(note) <= 300);

-- event and date, chosen by the guest
alter table gallery_photos add column if not exists event text check (event is null or char_length(event) <= 60);
alter table gallery_photos add column if not exists taken_on date;
