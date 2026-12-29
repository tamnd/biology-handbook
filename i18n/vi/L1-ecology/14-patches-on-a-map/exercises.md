---
title: Bài tập
source: content/L1-ecology/14-patches-on-a-map/exercises.md
source_hash: "e2aec36c"
translator: agent:l1-ch14
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Khi một bài nói về rìa, trước hết hãy hỏi hiệu ứng vào sâu bao xa. Khi bài nói về số loài, hãy hỏi xem danh sách.

::: exercise exr:l1-14-loss-or-breaking {level=1 kind=context}
Với mỗi trường hợp, hãy nói đó chủ yếu là mất môi trường sống, chủ yếu là chia nhỏ, hay cả hai.

1. Một đường dây điện cần một dải trống rộng 30 m và dài 40 km qua một khu rừng 3 000 kilômét vuông.
2. Một đầm lầy 200 hecta bị tháo nước từ một phía, và còn lại 80 hecta liền một mảnh.
3. Một nửa khu rừng thành ruộng, và nửa kia được chừa lại thành sáu mươi khu rừng nhỏ.
4. Một con đập làm ngập một thung lũng, và các đỉnh đồi thành đảo.
:::

::: exercise exr:l1-14-edge-per-hectare {level=1 kind=computation}
Bốn khu rừng hình vuông có 1, 4, 16 và 100 hecta.

1. Hãy cho cạnh của mỗi khu và chiều dài toàn bộ rìa của nó, tính bằng mét.
2. Mỗi khu có bao nhiêu mét rìa cho một hecta?
3. Khi diện tích tăng 4 lần thì số mét rìa cho một hecta giảm mấy lần?
:::

::: exercise exr:l1-14-park-core {level=1 kind=computation}
Một công viên hình vuông 25 hecta nằm trong thành phố. Tiếng ồn của đường phố vào sâu 50 m.

1. Phần nào của công viên không có tiếng ồn, và đó là bao nhiêu hecta?
2. Một lối mà xe đi được cắt công viên thành hai nửa bằng nhau. Bây giờ phần ấy là bao nhiêu? Bỏ qua diện tích của lối đi.
:::

::: exercise exr:l1-14-ten-dots {level=1 kind=data}
Đây là thời gian, tính bằng năm, để một nửa số loài chim tầng thấp mất đi [@ferraz2003].

| Cỡ của mảnh | Thời gian mất một nửa |
| --- | --- |
| Khoảng 1 đến 3 hecta, trung bình 1,8 | 5,0; 5,0; 4,6; 4,2; 6,3 |
| Khoảng 11 đến 13 hecta, trung bình 11,5 | 5,8; 10,4; 5,7; 9,0 |

1. Hãy tính trung bình của mỗi nhóm.
2. Diện tích lớn gấp mấy lần, và thời gian lớn gấp mấy lần?
3. Hai nhóm có chồng lên nhau không? Điều này nói gì về một mảnh riêng lẻ 11 hecta?
:::

::: exercise exr:l1-14-two-lists {level=1 kind=data}
Trong một ví dụ với những danh sách đặt ra, một hòn đảo nhỏ được tìm hai lần. Tháng 5 nó có các loài A, B, C, D, E, F, G và H. Tháng 11 nó có A, B, C, D, I, J, K và L.

1. Mỗi lần có bao nhiêu loài? Bao nhiêu loài đã mất, và bao nhiêu loài đã đến?
2. Loài M đến vào tháng 6 và mất vào tháng 9. Các danh sách có cho thấy nó không?
3. Vậy một nghiên cứu tìm hai lần mỗi năm thấy sự thay thế loài quá nhiều hay quá ít?
:::

::: exercise exr:l1-14-salamander-year {level=1 kind=data}
Hãy nhìn kì giông trong @fig:l1-14-frogs-2020. Nguy cơ của chúng là 18,8, 11,1, 5,5 và 5,3 phần trăm trong bốn mùa xuân.

1. Mùa hè năm 2020, với ba mùa xuân trong tay, bạn đã kết luận điều gì?
2. Mùa xuân năm 2021 làm gì với kết luận này?
3. Hãy nêu một thứ khác ngoài lượng xe có thể làm nguy cơ giảm từ năm này sang năm khác.
:::

::: exercise exr:l1-14-thousand-for-ten {level=2 kind=computation}
Các tác giả của nghiên cứu về chim đọc từ đồ thị của họ một quy tắc thô: diện tích lớn gấp 1 000 lần làm thời gian mất một nửa dài gấp 10 lần [@ferraz2003].

1. Hãy cho thấy điều này có nghĩa là: diện tích lớn gấp 8 lần làm thời gian dài gấp 2 lần.
2. Một mảnh 10 hecta có thời gian mất một nửa là 8 năm. Quy tắc cho bao nhiêu với 80 hecta và với 10 000 hecta?
3. Một khu bảo tồn phải giữ được một nửa số loài trong 100 năm. Quy tắc đòi diện tích nào, và bạn tin câu trả lời đến đâu?
:::

::: exercise exr:l1-14-road-to-balance {level=2 kind=derivation}
Hãy lấy hòn đảo được đặt ra ở @sec:islands-that-were-emptied. Trên bờ có 100 loài. Mỗi tháng một phần mười số loài còn vắng đến nơi, và một phần mười số loài đang có mất đi.

1. Gọi $S$ là số loài lúc đầu tháng. Hãy cho thấy số loài lúc cuối tháng là $10 + 0.8S$.
2. Hãy cho thấy khoảng cách tới 50, tức là $50 - S$, mỗi tháng chỉ còn 0,8 lần.
3. Hòn đảo bắt đầu trống không. Sau bao nhiêu tháng nó cách thế cân bằng không quá 5 loài?
4. Điều gì xảy ra nếu nó bắt đầu với 90 loài, như một đỉnh đồi bị một cái hồ mới cắt rời?
:::

::: exercise exr:l1-14-marked-beetles {level=2 kind=data}
Trong một ví dụ với những con số đặt ra, 240 con bọ cánh cứng đã đánh dấu được thả ở một khoảng trống giữa rừng. Về sau 18 con được tìm thấy ở khoảng trống nối với nó bằng một lối, và 5, 7 và 6 con ở ba khoảng trống không có lối.

1. Số bọ tới khoảng trống được nối gấp mấy lần số bọ tới một khoảng trung bình trong ba khoảng kia?
2. Nếu lối đi không có tác dụng gì, bạn chờ đợi bao nhiêu trong 36 con ở khoảng trống được nối?
3. Riêng một khối rừng này có cho thấy được rằng lối đi có tác dụng không? Bạn cần gì?
4. Ba khoảng trống không có lối nhỏ hơn khoảng được nối cùng với lối của nó. Bây giờ còn cách giải thích nào khác?
:::

::: exercise exr:l1-14-there-and-back {level=2 kind=computation}
Một con ếch phải qua đường hai lần trong một mùa xuân, tới vũng nước rồi trở về. Nguy cơ cho một lần qua là 28,3 phần trăm năm 2019 và 8,8 phần trăm năm 2020 [@leclair2021]. Giả sử hai lần qua độc lập với nhau.

1. Với mỗi nguy cơ, phần nào của số ếch sống qua cả hai lần?
2. Giả sử một con ếch phải làm như thế ba mùa xuân liền, luôn với cùng nguy cơ. Phần nào còn sống sau đó, nếu không có gì khác giết chúng?
3. Vì sao một chênh lệch về nguy cơ của một lần qua lại lớn lên qua cả đời?
:::

::: exercise exr:l1-14-lists-of-four {level=2 kind=computation}
Một ví dụ với những danh sách đặt ra: một khu rừng lớn có các loài cây từ 1 đến 8. Ba khu rừng nhỏ có các loài 1, 2, 3 và 9 (khu thứ nhất), 1, 2, 4 và 10 (khu thứ hai), và 1, 3, 5 và 11 (khu thứ ba). Tổng diện tích các khu nhỏ bằng diện tích khu lớn.

1. Mỗi khu có bao nhiêu loài, và ba khu nhỏ cùng nhau có bao nhiêu?
2. Các loài 4, 6, 7 và 8 chỉ mọc trong bóng râm, xa rìa. Các khu nhỏ giữ được bao nhiêu loài trong số này?
3. Bạn sẽ mua bên nào, và bạn phải quyết định điều gì trước khi trả lời được?
:::

::: exercise exr:l1-14-fifty-million {level=2 kind=estimation}
Một bản đồ thế giới tìm thấy khoảng 50 triệu mảnh rừng nhiệt đới, trung bình 29 hecta, và tất cả khoảng 50 triệu kilômét rìa [@brinck2017].

1. Tổng diện tích là bao nhiêu kilômét vuông?
2. Trung bình mỗi mảnh có bao nhiêu kilômét rìa?
3. Rìa của một hình vuông 29 hecta dài bao nhiêu? Hãy so với câu 2.
4. Sự khác nhau ấy cho bạn biết gì về cỡ của phần lớn các mảnh?
:::

::: exercise exr:l1-14-best-rectangle {level=3 kind=derivation}
Một mảnh là hình chữ nhật có các cạnh $a$ và $b$, và một hiệu ứng rìa vào sâu một khoảng $d$ từ mỗi phía, với $a \ge 2d$ và $b \ge 2d$.

1. Hãy cho thấy vùng lõi có diện tích $ab - 2d(a + b) + 4d^2$.
2. Hãy cho thấy $(a + b)^2 = (a - b)^2 + 4ab$.
3. Hãy kết luận rằng trong mọi hình chữ nhật cùng diện tích, hình vuông có nhiều vùng lõi nhất.
4. Một khu rừng ven sông phải là một dải rộng 150 m. Tầm ảnh hưởng $d$ nào làm nó không còn vùng lõi, dù nó dài bao nhiêu?
:::

::: exercise exr:l1-14-your-own-map {level=3 kind=estimation}
Hãy làm việc ở bàn với một ảnh vệ tinh hay một bản đồ in của một vùng mà bạn biết. Đừng ra ngoài vì bài này.

1. Chọn một hình vuông 10 km nhân 10 km có rừng bên trong. Hãy nói bạn đã chọn nó thế nào, để người khác làm lại được như vậy.
2. Đặt lên đó một lưới 100 điểm. Đếm số điểm rơi vào rừng, và số điểm nằm trong rừng cách rìa của nó không quá 100 m.
3. Ước lượng phần diện tích là rừng, và phần rừng cách một rìa không quá 100 m. Hãy cho một khoảng với mỗi con số.
4. So với con số 19 phần trăm rừng nhiệt đới cách một rìa không quá 100 m [@brinck2017]. Ngoài may rủi, vì sao con số của bạn có thể khác?
:::

::: exercise exr:l1-14-moss-on-a-stone {level=3 kind=context}
Rêu trên những hòn đá phẳng là nhà của ve bét và các con vật khác nhỏ hơn một milimét. Bạn được cắt rêu của mười sáu hòn đá trong một khu vườn thành hình bất kì, và sau đó đếm các con vật dưới kính hiển vi cùng một chuyên gia.

1. Hãy lập một thí nghiệm tách việc ít rêu hơn khỏi việc rêu bị chia thành nhiều mảnh hơn. Nói bạn cần những nhóm nào và mỗi nhóm có bao nhiêu hòn đá.
2. Nói bạn chia các hòn đá vào các nhóm thế nào, và đối chứng là gì.
3. Vẽ kết quả mà bạn chờ đợi nếu chỉ lượng rêu là quan trọng.
4. Thí nghiệm của bạn kết thúc sau sáu tháng. Nó nói được gì về một khu rừng, và không nói được gì?
:::
