-- Album: organised copies live in a public bucket under random names; the LIST of photos is only
-- returned by get_album() when the right passcode is supplied (only a hash of it is stored).
create extension if not exists pgcrypto with schema extensions;

create table if not exists album_settings (id int primary key default 1 check (id = 1), pass_hash text not null);
alter table album_settings enable row level security;      -- no policies: guests cannot read or write it

create table if not exists album_photos (
  id         uuid primary key default gen_random_uuid(),
  source_id  uuid,                                  -- gallery_photos.id of the original upload
  file       text not null,                         -- web copy in the album bucket
  thumb      text not null,
  album      text not null default 'Unsorted',
  caption    text,
  uploader   text,
  sort       int  not null default 0,
  created_at timestamptz not null default now()
);
alter table album_photos enable row level security;        -- no policies: only the secret key and the function below

create or replace function get_album(p text) returns jsonb
language plpgsql security definer set search_path = public, extensions as $$
begin
  if not exists (select 1 from album_settings where pass_hash = encode(digest(coalesce(p,''), 'sha256'), 'hex')) then
    perform pg_sleep(1.5);                          -- slows down passcode guessing
    return null;
  end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id',id,'file',file,'thumb',thumb,'album',album,'caption',caption,'uploader',uploader)
                   order by album, sort, created_at) from album_photos), '[]'::jsonb);
end $$;
revoke all on function get_album(text) from public;
grant execute on function get_album(text) to anon;

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('album', 'album', true, 5242880, array['image/jpeg']) on conflict (id) do nothing;
