function dbd_abi_ok() bind(c) result(ok)
  use iso_c_binding
  integer(c_int) :: ok
  real*8 :: explicit_eight
  ok = 0
  if (kind(1)==c_int .and. kind(1.0)==c_double .and. kind(1.0d0)==c_double .and. &
      kind(explicit_eight)==c_double .and. storage_size(1)==32 .and. storage_size(1.0)==64) ok=1
end function
