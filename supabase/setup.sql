-- Run once in Supabase: SQL Editor -> New query -> paste -> Run.

create table if not exists wishes (
  id         uuid primary key default gen_random_uuid(),
  name       text not null check (char_length(name) between 1 and 80),
  message    text not null check (char_length(message) between 1 and 600),
  attending  boolean,
  photo_path text check (photo_path is null or photo_path ~ '^[0-9a-f-]{36}\.jpg$'),
  approved   boolean not null default false,   -- family ticks this to show a wish on the wall
  created_at timestamptz not null default now()
);

alter table wishes enable row level security;

-- guests (anonymous) can read approved wishes and add new ones, nothing else
create policy "read approved wishes" on wishes for select to anon using (approved);
create policy "post a wish"          on wishes for insert to anon with check (approved = false);

-- photo bucket: public read, JPEG only, max 500 KB each (the page shrinks photos before upload)
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('wishes', 'wishes', true, 524288, array['image/jpeg'])
on conflict (id) do nothing;

create policy "upload wish photos" on storage.objects for insert to anon with check (bucket_id = 'wishes');

-- To show wishes instantly instead (no approval): change the default above to true,
-- and the insert policy check to (approved = true). Then set moderated:false in index.html.
