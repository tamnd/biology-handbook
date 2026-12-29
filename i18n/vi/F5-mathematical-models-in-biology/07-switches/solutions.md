---
title: Lời giải
source: content/F5-mathematical-models-in-biology/07-switches/solutions.md
source_hash: "03fffc5f"
translator: agent:f5-ch07
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-07-ready
1. Số hạng thứ nhất nói rằng mỗi giờ có $k$ bản sao được tạo ra, dù con số là bao nhiêu. Số hạng thứ hai nói rằng lượng mất đi là một phần cố định của số bản sao đang có.
2. Khi dừng, lượng tạo ra bằng lượng mất đi, nên $x = k/g = 60/0.5 = 120$ bản sao.
3. Ổn định. Ở dưới nó con số tăng, ở trên nó con số giảm, nên từ cả hai phía con số đều quay về.
4. Một nửa đáp ứng lớn nhất.
5. $u = (2.5 \pm \sqrt{6.25 - 4})/2 = (2.5 \pm 1.5)/2$, nên $u = 2$ hoặc $u = 0.5$.
:::

## Tự kiểm tra

::: answer chk:f5-07-two-stories
Ví dụ hai mươi điểm 5, hoặc mười điểm 0 và mười điểm 10. Trung bình là như nhau. Danh sách từng điểm phân biệt được chúng, và số bài có điểm từ 1 đến 9 cũng vậy.
:::

::: answer chk:f5-07-why-one-in-ten
Nếu phần lớn số ống vẫn trong, thì một ống có vi khuẩn mọc thường chỉ nhận một vi khuẩn, nên cả gia đình của nó có một mẹ. Một ống có một mẹ đầy và một mẹ rỗng sẽ cho số đọc nằm giữa đầy và rỗng, và trông như một gia đình bật một nửa.
:::

::: answer chk:f5-07-sign-of-heat
Run nhiều hơn cho nhiều nhiệt hơn: cộng. Nhiều nhiệt hơn làm bớt run: trừ. Một dấu trừ, nên vòng là âm tính. Nó giữ một mức.
:::

::: answer chk:f5-07-one-way
Không. Có một mũi tên đi tới enzyme, vì nó được tạo ra cùng với permease. Nhưng không có mũi tên nào quay về từ enzyme tới TMG, vì enzyme không cắt được TMG. Một vòng phải khép kín. Với lactose thì có một mũi tên mang dấu trừ quay về.
:::

::: answer chk:f5-07-half-ceiling
$q = 90/50 = 1.8$, nhỏ hơn 2. Khi không có tín hiệu, trạng thái dừng duy nhất là không. Các tế bào đang bật sẽ tắt, vì ở mọi số bản sao lượng mất đi đều lớn hơn lượng tạo ra.
:::

::: answer chk:f5-07-read-the-crossings
Hai giao điểm tiến về phía nhau: ranh giới đi lên và trạng thái bật đi xuống. Chúng gặp nhau ở 100 bản sao. Với một đường còn dốc hơn, chỉ còn giao điểm ở không.
:::

::: answer chk:f5-07-missing-rows
60 bản sao cần tín hiệu $30 - 25.1 = 4.9$, và 120 bản sao cần $60 - 56.1 = 3.9$ bản sao mỗi giờ. Bạn có thể tìm thấy tế bào có 120 bản sao, vì trạng thái này nằm trên nhánh trên, nơi con số lớn hơn cần tín hiệu lớn hơn. Trạng thái có 60 bản sao nằm ở đoạn giữa, là đoạn không ổn định. Không tế bào nào ở lại đó.
:::

::: answer chk:f5-07-three-cells
Chỉ tế bào thứ hai. Tế bào thứ nhất đi từ dưới lên, và 5 nằm dưới ngưỡng 7,2. Tế bào thứ hai đã được bật ở 9 và vẫn bật ở 5. Tế bào thứ ba bật ở 9, tắt ở 2, là giá trị dưới 2,4, và không bật lại ở 5.
:::

::: answer chk:f5-07-toggle-table
Ở 200 bản sao, đường này cho $250/5 = 50$, và ở 300 nó cho $250/10 = 25$. Các trạng thái dừng là điểm có $y = 50$, $x = 200$ và điểm có $y = 200$, $x = 50$, vì đường kia cũng đi qua đó. Trạng thái thứ ba, gần 111 và 111, không có trong bảng.
:::

::: answer chk:f5-07-toggle-start
Protein 2 dẫn trước, nên tế bào kết thúc ở 50 bản sao protein 1 và 200 bản sao protein 2. Với đúng 90 bản sao mỗi loại, mô hình giữ hai số bằng nhau, và tế bào đi tới 111 và 111. Bạn sẽ không thấy điều này trong một bình: khác biệt nhỏ nhất cũng lớn dần, và trong tế bào thật, sự ngẫu nhiên tạo ra những khác biệt như thế suốt.
:::

::: answer chk:f5-07-soft-group
Ở nồng độ 5, sáu trong mười quả trứng đang bật, nên cả nhóm cho 60 phần trăm. Với các ngưỡng bằng nhau, hàng ấy sẽ nhảy từ 0 lên 10 ở một nồng độ.
:::

::: answer chk:f5-07-long-enough
Không. Thời gian lưu lại trung bình của một bản sao là $1/g = 50$ giờ, nên sau 10 giờ, $e^{-0.2}$, khoảng 82 phần trăm số bản sao, vẫn còn đó mà không cần vòng nào. Bạn phải chờ vài lần 50 giờ.
:::

::: answer chk:f5-07-lake-signs
Nhiều cây hơn, ít đục hơn: trừ. Đục hơn, ít ánh sáng dưới đáy hơn: trừ. Nhiều ánh sáng dưới đáy hơn, nhiều cây hơn: cộng. Hai dấu trừ, nên vòng là dương tính.
:::

::: answer chk:f5-07-division-range
Không. Giá trị này nằm giữa hai ngưỡng, trên 16 đến 24 và dưới 32 đến 40. Bạn phải biết quá khứ: trước đó chất lỏng có đang phân chia hay không.
:::

::: answer chk:f5-07-recall
1. Cùng một giá trị trung bình có thể đến từ các tế bào đều bật một nửa và từ một hỗn hợp tế bào đầy và tế bào rỗng.
2. Họ pha loãng bình tới khi phần lớn số ống không nhận vi khuẩn nào, để từng vi khuẩn sinh sôi thành một gia đình, rồi đo gia đình ấy.
3. Đếm dấu trừ. Số chẵn là dương tính, số lẻ là âm tính.
4. Một chỗ cong và đủ độ mạnh, ở đây là $q$ lớn hơn 2.
5. Nó không ổn định: cú đẩy nhẹ nhất cũng lớn dần.
6. Một tín hiệu nằm giữa hai ngưỡng.
7. Chờ lâu hơn ở mỗi bước. Sự chậm thì khép lại.
8. Ở $k/g$. Tốc độ mất $g$ định ra thời gian.
9. Tốc độ thay đổi lớn hơn không ở dưới nó và nhỏ hơn không ở trên nó.
10. Rằng hai phân tử cùng tác động, nên ít phân tử thì làm được ít.
:::

## Bài tập

::: solution exr:f5-07-name-the-sign
1. Ba dấu trừ, một số lẻ: âm tính. Cú đẩy quay về với dấu ngược lại.
2. Nhiều băng hơn, ít ánh sáng được hấp thụ hơn: trừ. Ít ánh sáng hơn thì ít ấm hơn, nên ánh sáng và độ ấm đi cùng nhau: cộng. Ấm hơn, ít băng hơn: trừ. Hai dấu trừ: dương tính. Thêm một ít băng kéo theo thêm băng nữa.
3. Nhiều thức ăn trong dạ dày hơn, ít đói hơn: trừ. Đói hơn, nhiều thức ăn hơn: cộng. Một dấu trừ: âm tính.
:::

::: answer exr:f5-07-name-the-sign
1. âm tính. 2. dương tính. 3. âm tính.
:::

::: solution exr:f5-07-mean-of-two
Trung bình là $0.25 \times 5000 + 0.75 \times 10 = 1250 + 7.5 = 1257.5$ đơn vị. Không vi khuẩn nào có lượng gần con số ấy: trong 100 con, 25 con có 5 000 và 75 con có 10.
:::

::: answer exr:f5-07-mean-of-two
1. Khoảng 1 260 đơn vị. 2. Không con nào.
:::

::: solution exr:f5-07-table-to-states
Ở 20 lượng mất đi lớn hơn, ở 50 lượng tạo ra lớn hơn. Vậy có một trạng thái dừng nằm giữa 20 và 50, và con số rời xa nó về cả hai phía: không ổn định. Ở 200 lượng tạo ra lớn hơn, ở 300 lượng mất đi lớn hơn. Vậy có một trạng thái dừng nằm giữa 200 và 300, và con số đi về phía nó: ổn định. Không cũng là một trạng thái dừng, vì khi không có bản sao nào thì không có gì được tạo ra hay mất đi. Nó ổn định, vì ở 20 con số giảm. (Bảng được lập với $k = 150$ bản sao mỗi giờ. Các trạng thái ở 38 và 262.)
:::

::: answer exr:f5-07-table-to-states
1. Giữa 20 và 50, không ổn định; giữa 200 và 300, ổn định. 2. Có, ở không, ổn định.
:::

::: solution exr:f5-07-one-in-a-thousand
Mười lần phân chia để lại một phần $1/2^{10} = 1/1024$, tức khoảng mười bản sao. Muốn còn một bản sao thì phần ấy phải là 1 trên 10 000. Vì $2^{13} = 8192$ và $2^{14} = 16384$, cần 13 đến 14 lần phân chia.
:::

::: answer exr:f5-07-one-in-a-thousand
Khoảng mười; sau 13 đến 14 lần phân chia.
:::

::: solution exr:f5-07-follow-the-history
Ở 1 và 5, tế bào chưa vượt 7,2: tắt, tắt. Ở 8: bật. Ở 5 nó vẫn trên 2,4: bật. Ở 2: tắt. Ở 5 nó dưới 7,2: tắt.
:::

::: answer exr:f5-07-follow-the-history
tắt, tắt, bật, bật, tắt, tắt. Tín hiệu 5 xuất hiện với cả hai.
:::

::: solution exr:f5-07-induced-lose
1. $2^{2.17/2.38} = 2^{0.912} = 1.88$. 2. Tỉ số được nhân với $1.88/2 = 0.94$, nên nó giảm khoảng 6 phần trăm. 3. $0.93^{14} = 0.36$, khớp với 37 phần trăm. Không vi khuẩn nào phải tắt để có điều này. Các con đầy vẫn đầy, còn các con rỗng trở nên nhiều hơn vì chúng lớn nhanh hơn. Con số 6 phần trăm ở câu 2 và con số 7 phần trăm đo được là gần nhau, vì mỗi thời gian nhân đôi có sai số 0,07 giờ.
:::

::: answer exr:f5-07-induced-lose
1. Theo hệ số 1,88. 2. Khoảng 6 phần trăm. 3. Có, chúng khớp nhau, và không vi khuẩn nào phải tắt.
:::

::: solution exr:f5-07-steep-start
1. Độ dốc tăng $0.0874/0.0051 = 17$ lần, và TMG tăng $10/7 = 1.4$ lần. 2. Nó đếm tỉ lệ vi khuẩn rỗng chuyển sang đầy trong một thế hệ. 3. Không. Một đáp ứng dốc của từng vi khuẩn cũng cho được những con số như thế. Bằng chứng là phép thử với mỗi ống một vi khuẩn.
:::

::: answer exr:f5-07-steep-start
1. 17 và 1,4. 2. Tỉ lệ vi khuẩn bật lên trong mỗi thế hệ. 3. Không.
:::

::: solution exr:f5-07-ceiling-145
1. $q = 145/50 = 2.9$. Khi đó $q^2 - 4 = 4.41$, có căn là 2,1. Vậy $u = (2.9 \pm 2.1)/2$, tức 0,4 và 2,5: 40 và 250 bản sao. Không và 250 ổn định, 40 thì không. 2. Lượng tạo ra ở 250 bản sao là $145 \times 62500/72500 = 125$, và lượng mất đi là $0.5 \times 250 = 125$. 3. 45 nằm trên ranh giới 40, nên tế bào đi tới 250. Với $k = 125$, ranh giới ở 50, và cũng tế bào ấy rơi về không.
:::

::: answer exr:f5-07-ceiling-145
1. $q = 2.9$; 0 và 250 ổn định, 40 thì không. 2. Tạo ra 125 và mất đi 125. 3. Ở 250; tế bào kia kết thúc ở 0.
:::

::: solution exr:f5-07-faster-growth
1. $\ln 2/0.5 = 1.39$ giờ, khoảng 83 phút. 2. 50 phút là 0,833 giờ, nên $g = 0.693/0.833 = 0.83$ mỗi giờ và $q = 125/(0.83 \times 100) = 1.5$, nhỏ hơn 2. Trạng thái bật không còn, và tế bào tắt. 3. Giả thiết rằng $k$ giữ nguyên. Một tế bào lớn nhanh hơn thường cũng tạo protein nhanh hơn, và khi đó $q$ có thể thay đổi ít.
:::

::: answer exr:f5-07-faster-growth
1. 83 phút. 2. Không, $q$ giảm xuống 1,5. 3. Rằng mức trần $k$ không đổi theo thức ăn.
:::

::: solution exr:f5-07-hour-by-hour
Từ 40: lượng tạo ra là $125 \times 1600/11600 = 17.2$ và lượng mất đi là 20, nên số kế tiếp là 37,2. Rồi 33,8 và 29,8. Từ 60: lượng tạo ra là 33,1 và lượng mất đi là 30, nên được 63,1. Rồi 67,1 và 72,4. Hai hàng số rời xa 50, một đi xuống và một đi lên, và các bước lớn dần. Một giờ là thô, vì với tốc độ lúc đầu thì một nửa số bản sao mất đi trong giờ ấy, và các tốc độ thay đổi ngay trong giờ. Bước một phần mười giờ cho một hàng số tốt hơn.
:::

::: answer exr:f5-07-hour-by-hour
40; 37,2; 33,8; 29,8 và 60; 63,1; 67,1; 72,4. Chúng rẽ về hai phía ở ranh giới 50.
:::

::: solution exr:f5-07-test-for-memory
Hãy đo thuốc, enzyme và lượng enzyme mới tạo ra trong từng tế bào trong vài ngày. Đo cả tốc độ enzyme tàn đi khi mọi việc tạo ra bị chặn. Đối chứng: các tế bào chưa từng nhận thuốc. Nếu enzyme giảm đúng theo tốc độ mất của chính nó, thì không có vòng, chỉ có sự tàn đi chậm. Nếu thuốc vẫn còn trong tế bào, thì không có trí nhớ nào phải giải thích. Nếu enzyme mới vẫn được tạo ra ở tốc độ đầy đủ rất lâu sau khi thuốc mất, thì một vòng là lời giải thích có thể đúng. Phép thử tốt nhất là cắt vòng bị ngờ: khi đó tế bào có quên không?
:::

::: answer exr:f5-07-test-for-memory
Theo dõi thuốc, enzyme và lượng enzyme mới tạo ra trong từng tế bào, và đo sự tàn đi khi việc tạo ra bị chặn. Một sự giảm đúng theo tốc độ mất là bằng chứng chống lại một vòng.
:::

::: hint exr:f5-07-where-the-fold-starts
Đạo hàm của $u^2/(1 + u^2)$ là $2u/(1 + u^2)^2$. Muốn gập thì phải có một đoạn mà tín hiệu giảm trong khi $u$ tăng.
:::

::: answer exr:f5-07-where-the-fold-starts
1. $1 - 2\,q\,u/(1 + u^2)^2 < 0$ với một $u$ nào đó. 2. Phân số lớn nhất ở chỗ $1 + u^2 = 4u^2$, tức $u = 1/\sqrt{3}$, và ở đó nó bằng $9/(8\sqrt{3}) = 0.650$. Vậy $q > 8\sqrt{3}/9 = 1.54$.
:::

::: hint exr:f5-07-sharper-bend
Lượng tạo ra cho mỗi bản sao, tính theo điểm nửa, là $q\,u^{n-1}/(1 + u^n)$ nhân $g$. Hãy tìm chỗ nó lớn nhất: ở đó $u^n = n - 1$.
:::

::: answer exr:f5-07-sharper-bend
Giá trị lớn nhất của $u^{n-1}/(1 + u^n)$ là $(n - 1)^{(n-1)/n}/n$, và $q$ nhân với nó phải đạt tới 1. Với $n = 2$, giới hạn là $2/1 = 2$. Với $n = 4$, giới hạn là $4/3^{0.75} = 1.75$. Khi $n$ gần 1, giới hạn tiến về 1, nhưng $u$ tốt nhất tiến về không: ranh giới trượt về trạng thái rỗng. Trong bảng của các bản sao đơn lẻ không còn ranh giới nào, và một bản sao là đủ.
:::

::: hint exr:f5-07-unequal-sides
Lấy $v = 0, 0.25, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4$ cho đường thứ nhất và cùng các số ấy cho $u$ ở đường thứ hai.
:::

::: answer exr:f5-07-unequal-sides
Với $q_2 = 2.5$ có ba giao điểm: (2; 0,5), (1,1; 1,1) và (0,5; 2). Với $q_2 = 4$ có một, gần (0,15; 3,9). Trạng thái mà protein 1 dẫn trước đã gặp trạng thái không ổn định và biến mất cùng với nó. Một công tắc có hai bên chênh nhau quá nhiều thì có một trạng thái, như phiên bản thứ sáu.
:::

::: hint exr:f5-07-sort-the-eggs
Hãy chia trứng thành các nhóm, mỗi nhóm một nồng độ, rồi đếm. Với câu 3, hãy nhìn bảng mười quả trứng.
:::

::: answer exr:f5-07-sort-the-eggs
1. Ví dụ mười nồng độ, mỗi nồng độ 20 quả trứng. Tỉ lệ trứng bật ở mỗi nồng độ là tỉ lệ các ngưỡng nằm dưới nó. 2. Mỗi quả trứng chỉ được thử một lần, nên bạn chỉ biết ngưỡng của nó ở trên hay ở dưới một nồng độ. 3. Ví dụ: số mũ của cả nhóm trộn độ dứt khoát của từng quả trứng với độ trải của các ngưỡng. Mười quả trứng dứt khoát với ngưỡng khác nhau cho một đường cong mềm. Hãy đo từng quả trứng và tìm những giá trị nằm giữa bật và tắt.
:::
