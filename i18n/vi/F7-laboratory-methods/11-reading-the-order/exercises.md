---
title: Bài tập
source: content/F7-laboratory-methods/11-reading-the-order/exercises.md
source_hash: "a230b6ae"
translator: agent:f7-ch11
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Số liệu tự đặt được ghi rõ.

::: exercise exr:f7-11-gel-by-hand {level=1 kind=data}
Từ dưới lên trên, các vạch của một bản gel nằm ở các làn G, A, A, T, T, C.

1. Viết mạch mới theo chiều 5' đến 3'.
2. Viết mạch khuôn theo chiều 5' đến 3'.
3. Làn T có bao nhiêu vạch, và chuỗi nào trong làn T ngắn hơn?
:::

::: exercise exr:f7-11-draw-the-lanes {level=1 kind=context}
Vẽ bản gel bốn làn cho một mạch mới đọc là T, T, A, G, C, A, T. Đặt chuỗi ngắn nhất ở dưới cùng. Rồi vẽ bên cạnh bản gel cho trường hợp một nửa số mạch khuôn có C ở chỗ của G.
:::

::: exercise exr:f7-11-stop-lottery {level=2 kind=computation}
Trong một ống tự đặt, ở mỗi chữ T enzyme lấy một chữ dừng với xác suất 0,02.

1. Sau 50 chữ T, phần nào của các chuỗi vẫn đang dài ra?
2. Phần nào kết thúc ở chữ T đầu tiên, và phần nào ở chữ T thứ 50?
3. Vạch của chữ T thứ 50 phải mạnh ít nhất bằng nửa vạch của chữ đầu tiên. Xác suất dừng lớn nhất làm được điều này là bao nhiêu?
:::

::: exercise exr:f7-11-pile-of-pictures {level=1 kind=data}
Bốn bức ảnh của ba đốm, bức này sau bức kia. Đốm 1: xanh lục, cam, cam, xanh dương. Đốm 2: tím, xanh lục, xanh dương, xanh lục. Đốm 3: cam, cam, cam, cam. Xanh lục là A, xanh dương là C, tím là G và cam là T, như ở @fig:f7-11-rounds.

1. Viết ba đoạn đọc.
2. Trong bức ảnh thứ năm, đốm 3 sáng cam và xanh dương cùng lúc, mỗi màu một nửa. Hãy nêu hai nguyên nhân.
3. Bức ảnh nào nữa sẽ giúp bạn chọn giữa hai nguyên nhân?
:::

::: exercise exr:f7-11-halfway {level=2 kind=derivation}
Trong mỗi vòng, một phần $q$ số mạch bị lệch nhịp.

1. Chứng tỏ rằng phần còn đúng nhịp sau $n$ vòng là $(1-q)^n$. Bạn giả định gì về các vòng?
2. Tìm vòng mà ở đó một nửa số mạch đã lệch nhịp, với $q = 0.014$ và với $q = 0.009$.
3. Chứng tỏ rằng với $q$ nhỏ, vòng này là khoảng $0.69/q$.
:::

::: exercise exr:f7-11-one-bad-field {level=2 kind=data}
Hãy lấy các con số của @ex:f7-11-bad-field.

1. Nếu cả 19 ô đều như ô 1208, tỉ lệ chữ sai ở vòng 83 sẽ là bao nhiêu?
2. Một ô ấy nâng tỉ lệ của cả vòng lên bao nhiêu lần?
3. Một chương trình chỉ nhìn giá trị trung bình của mỗi vòng. Trong 19 ô phải có bao nhiêu ô hỏng thì tỉ lệ của vòng mới vượt 5 trong 100? Bạn có tin chương trình này không?
:::

::: exercise exr:f7-11-group-of-letters {level=2 kind=derivation}
Một loại lỗ nano mới có chỗ hẹp chứa $m$ chữ.

1. Có bao nhiêu mức với $m = 3$, 5 và 9?
2. Trong một dãy $r$ chữ giống nhau với $r \ge m$, dòng điện giữ nguyên qua bao nhiêu mức liên tiếp?
3. Chỗ hẹp dài hơn tạo ra nhiều mức hơn, và chúng nằm sát nhau hơn. Nó làm tốt hơn điều gì? Hai mong muốn nào đối với một cái lỗ mâu thuẫn nhau ở đây?
:::

::: exercise exr:f7-11-circle-time {level=2 kind=estimation}
Một enzyme chép ba chữ mỗi giây (con số tự đặt, đúng về cỡ độ lớn). Mảnh DNA có 13 500 chữ.

1. Mười lượt mất bao lâu, tính bằng giờ?
2. Chất màu và ánh sáng làm enzyme hỏng sau 30 giờ. Một mảnh 30 000 chữ được bao nhiêu lượt?
3. Người lập kế hoạch phải chọn giữa những gì?
:::

::: exercise exr:f7-11-five-reads {level=2 kind=computation}
Lỗi của một đoạn đọc là 0,1 ở mỗi chỗ, như ở các đoạn đọc qua lỗ thời đầu. Mọi đoạn đọc sai nêu cùng một chữ sai.

1. Với 3 đoạn đọc, đa số sai thường xuyên đến đâu?
2. Với 5 đoạn đọc, nó sai ở 0,00856 số chỗ. Trong 12 157 105 chữ của nấm men, đó là bao nhiêu chỗ?
3. Với 9 đoạn đọc, con số là 0,00089. Có đúng là độ sâu lớn hơn bù được cho đoạn đọc kém hơn không? Các lỗi phải thoả điều gì?
:::

::: exercise exr:f7-11-plan-with-e {level=2 kind=computation}
Hệ gene của nấm men có 12 157 105 chữ. Một đoạn đọc ngắn có 150 chữ.

1. Bao nhiêu đoạn đọc cho độ sâu 8?
2. Theo quy tắc, ở độ sâu 8 có bao nhiêu chữ không có đoạn đọc nào?
3. Từ độ sâu nào thì bạn chờ đợi chưa đến một chữ không có đoạn đọc?
4. Hãy nêu hai lí do vì sao con số thật lớn hơn.
:::

::: exercise exr:f7-11-why-e {level=3 kind=derivation}
Một hệ gene có $G$ chữ, và $N$ đoạn đọc dài $L$ chữ rơi lên nó một cách ngẫu nhiên. Hãy bỏ qua các đầu nhiễm sắc thể.

1. Xác suất để một đoạn đọc *không* nằm trên một chữ cho trước là bao nhiêu?
2. Xác suất để không đoạn nào trong $N$ đoạn đọc nằm trên chữ ấy là bao nhiêu?
3. Chứng tỏ rằng con số này tiến gần đến $e^{-c}$ với $c = NL/G$ khi $G$ lớn hơn $L$ rất nhiều.
4. Bước nào sai với một đoạn xuất hiện hai lần trong hệ gene?
:::

::: exercise exr:f7-11-run-vote {level=2 kind=data}
Hãy dùng các con số cho những dãy mười chữ: 155 đúng, 27 quá ngắn, 8 quá dài.

1. Nếu nhiều đoạn đọc nằm trên một dãy như thế, độ dài nào có đa số?
2. Làm tương tự với mười hai chữ: 29 đúng, 39 quá ngắn, 14 quá dài.
3. Giữa những độ dài nào thì độ sâu thôi giúp ích và bắt đầu dẫn đi lạc? Bạn đã giả định thêm điều gì về mọi dãy có cùng độ dài?
:::

::: exercise exr:f7-11-find-the-doubt {level=1 kind=context}
Với mỗi phát hiện, hãy nêu nguyên nhân mà bạn sẽ kiểm tra trước tiên, và cách kiểm tra.

1. Mọi đoạn đọc của một tệp kết thúc bằng một hàng dài chữ G.
2. Trong một vòng, một góc của tấm kính có số lỗi gấp năm lần.
3. Một chữ khác với hệ gene đã biết trong 14 của 30 đoạn đọc.
4. Ở một dãy 14 chữ A, gần như mỗi đoạn đọc qua lỗ cho một độ dài khác.
:::

::: exercise exr:f7-11-order-of-tests {level=3 kind=data}
Mở `rounds.csv` của bộ dữ liệu `yeast-two-reads`. Cột `score_under_30` của nó đếm những chữ mà máy kém chắc hơn.

1. Vẽ phần chữ sai và phần chữ không chắc theo vòng.
2. Hai đường khớp nhau ở những vòng nào, và không khớp ở những vòng nào?
3. Máy có biết rằng vòng 83 tệ không? Từ đó rút ra điều gì cho một chương trình vứt bỏ các chữ không chắc?
:::

::: exercise exr:f7-11-methods-section {level=3 kind=context}
Hãy tìm một bài báo mở có đọc DNA của một nấm men, một cây hay một vi khuẩn vô hại. Xem phần phương pháp và ghi lại: cách đọc và cái máy, độ dài các đoạn đọc, độ sâu trung bình, phần các đoạn đọc không tìm được chỗ, và một đối chứng với DNA đã biết. Trong năm điều ấy, điều nào thiếu? Hãy viết một câu về điều mà vì thế bạn không biết.
:::
