---
title: Kiểm thử qua các quy mô
source: content/F6-programming-for-biologists/06-tests/07-tests-across-scales.md
source_hash: "32d702b2"
translator: agent:f6-ch06
reviewed_by: ""
---

Bạn đang sống nhờ những bài kiểm thử mà không ai viết ra. Trước khi một tế bào phân chia, nó chép DNA của mình, và bản chép được kiểm tra trong lúc chép rồi thêm một lần nữa khi đã chép xong. Hãy đi theo các lần kiểm tra ấy từ trong ra ngoài, từ một chữ cái tới cả một ngành khoa học.

**Một chữ cái.** Enzyme chép DNA đặt một chữ mới đối diện với mỗi chữ cũ. Nếu chỉ nhờ việc chọn chữ, nó sai khoảng một lần trong 10 000 chữ [@kunkel2009]. Với 6 tỉ chữ của bạn, như thế là 600 000 chỗ sai ở mỗi lần phân chia.

**Một lượt của enzyme.** Nhiều enzyme trong số này kiểm tra chữ cuối cùng trước khi đi tiếp. Nếu nó không khớp, chúng cắt nó ra và thử lại. Số lỗi giảm đi 10 đến 100 lần.

**Một mạch mới.** Sau đó, những protein khác đi theo bản chép, tìm các cặp không khớp và sửa chúng. Chúng làm số lỗi giảm thêm 100 đến 1 000 lần nữa [@kunkel2009]. @fig:f6-06-three-checks cho thấy sau mỗi lần kiểm tra còn lại bao nhiêu chỗ sai.

::: figure fig:f6-06-three-checks {fig=f6-06-three-checks width=1 alt="Ba bậc đi xuống từ trái sang phải trên thang lũy thừa của mười, cho số chữ sai còn lại trong 10 triệu chữ đã chép. Sau khi chọn chữ còn khoảng 1 000. Sau khi đọc sửa còn 10 đến 100. Sau khi sửa cặp sai còn nhiều nhất là 1, và ở trường hợp tốt nhất là 1 trong 100 bản chép dài như thế. Hình vẽ nhỏ trên mỗi bậc cho thấy enzyme trên mạch, một chữ bị cắt ra, và một protein sửa chữa trên mạch đã xong."}
Số chữ sai còn lại trong 10 triệu chữ đã chép. Không lần kiểm tra nào hoàn hảo. Ba lần nối tiếp nhau để lại ít hơn một nghìn lần, thậm chí ít hơn một trăm nghìn lần. Tính từ các khoảng giá trị trong [@kunkel2009].
:::

Không lần nào trong ba lần kiểm tra là đủ tốt cho một hệ gene. Nối tiếp nhau thì đủ, vì một chỗ sai phải lọt qua cả ba. Đó cũng là lí do để dùng đáp số đã biết, các quy tắc và `go vet` cùng nhau. Sự giống nhau này có giới hạn: tế bào không có sẵn một đáp số đúng. Nó so mạch mới với mạch cũ, và một lỗi đã nằm trong mạch cũ thì được chép lại y nguyên.

**Một chương trình.** Bài kiểm thử của các hàm nhỏ đi trước, như trong chương này. Rồi đến bài kiểm thử của cả chương trình: một tệp nhỏ, mà ai đó đã tính tay kết quả, đi vào ở đầu này, và con số ở đầu kia phải khớp. Chương trình lớn của tập này sẽ có một tệp như thế ở Chương 16.

**Một phòng thí nghiệm.** Một bài kiểm thử đã viết ra thì chạy lại sau mỗi lần sửa, cho mỗi người sửa chương trình. Greg Wilson và các cộng sự khuyên những người vừa nghiên cứu vừa viết chương trình hãy giữ một ví dụ đơn giản hoặc một bộ dữ liệu thử nhỏ, để ai cũng xem được chương trình có chạy đúng không [@wilson2017].

**Một ngành khoa học.** Ảnh trong gương của MsbA đã lọt qua phòng thí nghiệm, qua những người phản biện và qua tạp chí. Nó bị phát hiện khi một nhóm khác giải cấu trúc của một họ hàng của protein ấy bằng những công cụ khác [@petsko2007]. Một con đường thứ hai dẫn tới cùng một đáp số là bài kiểm thử lớn nhất. Nó đã mất năm năm. Một lần chạy với một phân tử đã biết hình dạng hẳn là con đường ngắn hơn.

::: check chk:f6-06-two-filters
Lần kiểm tra thứ nhất để lọt 1 trong 100 lỗi, và lần kiểm tra thứ hai, thuộc loại khác, để lọt 1 trong 50. Trong 10 000 lỗi, có bao nhiêu lỗi lọt qua cả hai? Bạn đã giả định điều gì về hai lần kiểm tra?
:::
