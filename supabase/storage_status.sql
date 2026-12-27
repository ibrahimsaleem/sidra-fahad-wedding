-- How full is the free 1 GB storage? Readable by anyone (numbers only, no file names).
create or replace function storage_status() returns jsonb language sql security definer set search_path = public as $$
  select jsonb_build_object('used', coalesce(sum((metadata->>'size')::bigint),0), 'limit', 1000000000) from storage.objects
$$;
revoke all on function storage_status() from public;
grant execute on function storage_status() to anon;
