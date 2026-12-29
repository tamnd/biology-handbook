---
title: Bài tập
source: content/M1-proteins-and-enzymes/14-blocking-an-enzyme/exercises.md
source_hash: "60822f1c"
translator: agent:m1-ch14
reviewed_by: ""
---

Một sao là một bài toán ngắn, hai sao chiếm một trang, và ba sao đòi bạn gom nhiều ý lại với nhau. Bài nào cho các con số đặt ra thì có nói rõ.

::: exercise exr:m1-14-name-the-kind {level=1 kind=context}
Hãy gọi tên kiểu chất chặn cho mỗi mô tả: cạnh tranh, phi cạnh tranh, không cạnh tranh hay không thuận nghịch.

1. Tốc độ cực đại vẫn như trước, nhưng bạn cần nhiều cơ chất gấp năm lần để có một nửa của nó.
2. Sau khi pha loãng một nghìn lần và chờ một giờ, enzyme vẫn bị chặn như trước.
3. Ở mỗi nồng độ cơ chất, tốc độ là 40 % tốc độ khi không có chất chặn.
4. Ở cơ chất thấp bạn không thấy gì. Ở cơ chất cao, tốc độ thấp hơn hẳn.
:::

::: exercise exr:m1-14-rescue {level=1 kind=computation}
Succinate dehydrogenase từ tim giữ succinate với một hằng số \qty{355}{μmol/L} và malonate với \qty{14.8}{μmol/L}. Một cái ống có \qty{148}{μmol/L} malonate.

1. Hằng số biểu kiến cho succinate tăng theo thừa số nào?
2. Bạn cần bao nhiêu succinate để có một nửa tốc độ cực đại?
3. Bao nhiêu để có 90 % của nó?
:::

::: exercise exr:m1-14-fill-the-bag {level=1 kind=computation}
Hãy đổ đầy túi đậu cho một enzyme với $[\text{S}] = 2\,K_\mathrm{M}$ và một chất chặn cạnh tranh ở $3\,K_\mathrm{i}$. Bắt đầu với 10 hạt trắng.

1. Bao nhiêu hạt đỏ và hạt đen được bỏ vào?
2. Phần đỏ của các lần bốc là bao nhiêu?
3. Bạn chờ đợi bao nhiêu trong 40 lần bốc là màu đỏ?
:::

::: exercise exr:m1-14-stomach-and-platelet {level=1 kind=context}
Một tế bào của thành dạ dày và một tiểu cầu gặp cùng một aspirin. Sau một ngày, tế bào lại làm ra prostaglandin, còn tiểu cầu chẳng làm ra tín hiệu nào của nó. Vì sao chúng khác nhau?
:::

::: exercise exr:m1-14-count-molecules {level=1 kind=estimation}
Trong một cái đĩa, \qty{25}{nmol/L} indinavir đã đủ để dừng sự lây lan của HIV giữa các tế bào [@dorsey1994]. Lấy một tế bào có thể tích \qty{1}{pL}, tức là $10^{-12}$ lít, và giả sử bên trong có cùng nồng độ với bên ngoài. Có bao nhiêu phân tử indinavir trong tế bào? Lấy $6\times10^{23}$ phân tử trong một mol.
:::

::: exercise exr:m1-14-wall-comes-back {level=1 kind=computation}
Protein gắn penicillin 5 mất penicillin của nó với thời gian bán huỷ khoảng 10 phút. Toàn bộ nó bị chặn, rồi penicillin tự do được rửa đi.

1. Phần nào làm việc lại được sau 30 phút?
2. Phần nào sẽ làm việc được sau 30 phút nếu thời gian bán huỷ là 5 giờ?
3. Trong hai enzyme, một tế bào đang phân chia thiếu enzyme nào hơn?
:::

::: exercise exr:m1-14-read-the-table {level=2 kind=data}
Bảng có các con số đặt ra. Một enzyme được đo khi không có chất chặn và khi có \qty{4}{μmol/L} một chất mới. Tốc độ tính bằng μmol/L trong một phút.

| Cơ chất (µmol/L) | Tốc độ, không chất chặn | Tốc độ với chất ấy |
| --- | --- | --- |
| 1 | 16,7 | 6,2 |
| 2 | 28,6 | 11,8 |
| 5 | 50,0 | 25,0 |
| 10 | 66,7 | 40,0 |
| 20 | 80,0 | 57,1 |
| 50 | 90,9 | 76,9 |

1. Tính phần còn lại cho dòng đầu và dòng cuối. Điều này loại trừ những kiểu chất chặn nào?
2. Tốc độ cực đại là 100 khi có và khi không có chất ấy. Hãy đọc $K_\mathrm{M}$ từ cột thứ hai.
3. Cơ chất nào sẽ cho một tốc độ 50 khi có chất ấy? Dùng một dòng của bảng và @eq:m1-14-competitive.
4. Tính $K_\mathrm{i}$.
:::

::: exercise exr:m1-14-half-rate {level=2 kind=derivation}
Nồng độ của một chất chặn làm giảm tốc độ còn một nửa thì phụ thuộc vào kiểu chất chặn và vào cơ chất.

1. Xuất phát từ @eq:m1-14-competitive và suy ra $[\text{I}] = K_\mathrm{i}(1 + [\text{S}]/K_\mathrm{M})$ cho một nửa tốc độ.
2. Làm tương tự cho một chất chặn không cạnh tranh.
3. Làm tương tự cho một chất chặn phi cạnh tranh.
4. Một bài báo chỉ cho "một nửa tốc độ ở 3 µmol/L". Với kiểu nào trong ba kiểu thì bạn biết $K_\mathrm{i}$ từ điều này?
:::

::: exercise exr:m1-14-hiv-variant {level=2 kind=data}
Một phòng thí nghiệm đo hai dạng của protease HIV ở \qty{37}{°C} và pH 5,0 [@maseko2019]. Cột cuối là nồng độ indinavir làm giảm tốc độ còn một nửa.

| Enzyme | $K_\mathrm{M}$ (µmol/L) | $k_\mathrm{cat}$ (1/s) | Nửa tốc độ (nmol/L) |
| --- | --- | --- | --- |
| dạng thường | 128,6 | 1,067 | 3,44 |
| biến thể | 198,0 | 0,446 | 33,56 |

1. Tính hiệu quả $k_\mathrm{cat}/K_\mathrm{M}$ của cả hai, và tỉ số của chúng.
2. Biến thể cần nhiều indinavir gấp bao nhiêu lần?
3. Bạn nghĩ dạng nào sẽ thắng ở một người không dùng thuốc, và vì sao?
4. Các con số nói gì về một thứ thuốc có mặt, nhưng ở nồng độ quá thấp? Hãy so hai dạng ở \qty{50}{nmol/L} indinavir. Phần còn lại là $1/(1 + [\text{I}]/h)$, với $h$ lấy từ cột cuối.
:::

::: exercise exr:m1-14-new-mushroom {level=2 kind=context}
Một dịch nuôi của một cây nấm làm chậm một enzyme còn một phần năm. Bạn có enzyme, cơ chất của nó, một cách đo tốc độ, và bao nhiêu dịch nuôi tuỳ ý.

1. Tác dụng có thể đến từ acid trong dịch nuôi, hoặc từ một thứ gì đó quấy rối phép đo chứ không phải enzyme. Hãy cho một đối chứng cho mỗi khả năng.
2. Hãy lập thí nghiệm cho biết chất chặn có nhả enzyme ra hay không.
3. Hãy lập thí nghiệm phân biệt cạnh tranh, phi cạnh tranh và không cạnh tranh. Bạn dùng bao nhiêu nồng độ cơ chất, và chúng nằm ở đâu?
4. Kết quả nào sẽ khiến bạn nói "tôi chưa biết"?
:::

::: exercise exr:m1-14-platelet-days {level=2 kind=data}
Bảng có các con số đặt ra theo kiểu thí nghiệm của Roth và Majerus. Một người uống aspirin vào ngày 0. Mức nhận aspirin phóng xạ của các tiểu cầu được cho dưới dạng phần của mức nhận trước đó.

| Ngày | 1 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mức nhận (%) | 0 | 1 | 23 | 46 | 71 | 93 | 100 |

1. Vẽ các điểm và một đường thẳng qua các ngày 2 đến 10.
2. Bao nhiêu phần trăm trở lại trong một ngày? Đời sống của một tiểu cầu suy ra từ đó là bao nhiêu?
3. Vì sao đường ấy thẳng, chứ không cong như trong sự phân rã của một nguyên tố phóng xạ?
:::

::: exercise exr:m1-14-newspaper {level=2 kind=context}
Một tờ báo viết: "Statin giảm cơn đau tim đi một phần ba. Mọi người đều nên uống một viên." Trong thử nghiệm của @ev:m1-14-four-thousand, 28,0 % số người không uống statin và 19,4 % số người có uống đã có một biến cố tim mạch lớn.

1. Câu đầu có đúng không?
2. Một nhóm người khoẻ mạnh đặt ra có nguy cơ 1,5 % trong cùng khoảng thời gian. Giả sử thay đổi tương đối là như nhau. Bao nhiêu trong 1 000 người được tránh một biến cố?
3. Hãy nêu hai điều bạn cần biết trước khi có thể đánh giá câu thứ hai.
:::

::: exercise exr:m1-14-other-scissors {level=2 kind=data}
Ấu trùng từ thuốc lá thường có hoạt tính ruột là 100 đơn vị, và một chất ức chế của lá có thể chặn 78 % của nó. Ấu trùng từ các cây nhiều chất ức chế làm ra nhiều gấp 2,5 lần loại hoạt tính mà chất ức chế không chặn được.

1. Có bao nhiêu đơn vị còn làm việc được ở một ấu trùng từ thuốc lá thường khi nó tới một chiếc lá nhiều chất ức chế?
2. Bao nhiêu ở một ấu trùng đã chuyển đổi?
3. Một người lai giống muốn một cây giữ được sự bảo vệ của nó. Hãy đề nghị một ý và một phép thử cho nó.
:::

::: exercise exr:m1-14-flow-limit {level=3 kind=derivation}
Một enzyme ở giữa một con đường phải chở một dòng $f$, cho dưới dạng phần của tốc độ cực đại của nó. Viết $i$ cho $[\text{I}]/K_\mathrm{i}$.

1. Với một chất chặn cạnh tranh, hãy tìm xem bao nhiêu cơ chất đứng trước enzyme khi dòng chảy ổn định.
2. Với một chất chặn không cạnh tranh và với một chất chặn phi cạnh tranh, hãy tìm $i$ lớn nhất mà tại đó dòng chảy vẫn chở được.
3. Thay $f = 0.8$ và $i = 2$, và nói bằng lời điều gì xảy ra trong ba trường hợp.
4. Chặn một enzyme có nhiều năng lực dư thường ít ảnh hưởng tới một tế bào. Hãy giải thích điều này bằng kết quả của bạn ở phần 2.
:::

::: exercise exr:m1-14-design-from-top {level=3 kind=context}
Một enzyme của một kí sinh trùng đặt ra lấy một phân tử nước và thêm nó vào một carbon phẳng mang một oxygen nối đôi trong một vòng nhỏ. Vòng mở ra. Con người không có enzyme này.

1. Hãy phác cơ chất ở carbon ấy, và chặng giữa.
2. Hãy đề nghị một nhóm bền cho chỗ này, và nói liên kết nào không được mở ra.
3. Phân tử của bạn chặn enzyme trong một cái ống với $K_\mathrm{i}$ = \qty{2}{nmol/L}. Hãy nêu bốn điều bạn vẫn phải chứng minh trước khi nó có thể giúp một con người.
4. Sau một năm, xuất hiện một kí sinh trùng mà phân tử của bạn không dừng được. Hãy cho ba thay đổi khác nhau có thể giải thích điều đó, và một thí nghiệm cho mỗi thay đổi.
:::
