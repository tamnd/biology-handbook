---
title: Phê phán mô hình
source: content/F5-mathematical-models-in-biology/15-criticism/index.md
source_hash: "2a693ccc"
translator: agent:f5-ch15
reviewed_by: ""
---

::: figure fig:f5-15-opening-plate {fig=f5-15-opening-plate width=1 alt="Bên trái là một rãnh hẹp, kín ở đáy và hở ở trên, có bốn vi khuẩn hình que xếp thành một hàng. Con thấp nhất có màu sẫm và được ghi là con được theo dõi. Bên phải là các chấm cho chiều dài của nó theo thời gian từ 0 đến 320 phút. Chấm rỗng lúc mới sinh nằm giữa 1,5 và 2,6 micrômét, chấm đặc lúc phân chia nằm giữa 3,5 và 4,8."}
Trái: các vi khuẩn trong một rãnh rộng bằng một tế bào, là hình vẽ. Phải: mười tế bào đầu tiên của một dòng ở 37 °C, mỗi tế bào có một chấm rỗng lúc mới sinh và một chấm đặc lúc phân chia. Dữ liệu từ [@tanouchi2017].
:::

Một vi khuẩn hình que nằm ở đầu kín của một rãnh rộng vừa bằng tế bào. Đó là *Escherichia coli*, lúc mới sinh dài khoảng hai micrômét. Một máy ảnh chụp mỗi phút một tấm. Sau chừng nửa giờ, chiếc que dài hơn gấp đôi rồi tách ra ở giữa. Một tế bào con ở lại đầu kín. Con kia bị đẩy về phía đầu hở, nơi một dòng thức ăn cuốn các tế bào đi.

Yu Tanouchi và cộng sự đã theo dõi những tế bào như thế qua 70 thế hệ trong 279 dòng, và công bố miễn phí mọi chiều dài đo được [@tanouchi2017]. Trong 160 dòng ở 37 °C, chiều dài trung bình là 2,11 µm lúc mới sinh và 4,55 µm lúc phân chia.

Vậy đây là một mô hình gói trong một dòng: tế bào chạy một chiếc đồng hồ, và trong lúc đồng hồ chạy, chiều dài của nó được nhân với 2,155. Mô hình có một tham số, và nó cho đúng chiều dài trung bình lúc phân chia đến chữ số cuối cùng được in ra. Khi theo dõi các tế bào con, nó cũng cho đúng chiều dài trung bình của chúng lúc mới sinh. Ở hai nhiệt độ khác nó cũng làm được như vậy.

Mô hình này sai. Chính các tế bào trong bộ dữ liệu ấy nói điều đó, một khi bạn biết phải hỏi gì. Đó là câu hỏi của chương này: một mô hình khớp với dữ liệu, vậy làm sao tìm ra được liệu nó có sai hay không?

## Mục tiêu

Sau chương này bạn có thể:

- nói sự ăn khớp nào giữa mô hình và dữ liệu không phải là phép thử, vì không đối thủ nào có thể trượt;
- tính phần dư, vẽ chúng ra, và đọc được một cái dốc, một cái bát hay một cái quạt;
- thử một mô hình trên dữ liệu mà phép khớp chưa thấy, và nói vì sao thêm tham số có thể làm kết quả này tệ đi;
- đổi từng con số của mô hình đi một phần trăm và tìm ra con số mà kết quả dựa vào;
- đặt một đối thủ có cơ chế khác bên cạnh mô hình, và tìm phép đo mà ở đó hai bên bất đồng.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được câu nào, hãy đọc lại chỗ được nêu tên sau câu hỏi đó.

::: check chk:f5-15-ready
1. Tham số của một mô hình là gì, và giả định là gì? (Chương 1, Mô hình dùng để làm gì.)
2. Một quy tắc biến mỗi số $x$ thành $0.5 x + 3$. Hãy tìm điểm bất động của nó, và nói điểm đó hút hay đẩy. (Chương 2, Những bước rời rạc.)
3. Phép khớp bình phương tối thiểu làm cho cái gì nhỏ nhất có thể? (Chương 14, Khớp mô hình với dữ liệu.)
4. Một chiều dài được nhân với 1,02 trong mỗi bước. Sau 35 bước nó đã tăng khoảng bao nhiêu lần? (Tập F1, chương Tăng trưởng.)
5. Hai bộ số có cùng trung bình và cùng độ lệch chuẩn. Đồ thị của chúng có bắt buộc phải giống nhau không? (Tập F4, chương Nhìn trước đã.)
:::

## Bản đồ của chương

@fig:f5-15-chapter-map cho thấy lối đi. Chặng đầu dựng một mô hình khớp với dữ liệu. Ba chặng tiếp theo tấn công nó từ ba phía. Rồi đến một đối thủ, và một thí nghiệm phân định giữa hai đối thủ.

::: figure fig:f5-15-chapter-map {fig=f5-15-chapter-map width=0.9 alt="Một lối đi có tám chặng xếp thành hai hàng, mỗi chặng có một hình nhỏ: một chiếc que trong rãnh, các chấm nằm dốc quanh một đường, một cái hộp đóng, một cái bập bênh, hai mũi tên rẽ ra hai phía, một cái cân, ba vòng tròn lớn dần, và một tam giác cảnh báo."}
Tám chặng, theo thứ tự bạn gặp: @sec:rods-that-divide-in-a-channel, @sec:residuals-with-a-pattern, @sec:data-the-fit-has-not-seen, @sec:sensitive-to-one-percent, @sec:a-rival-with-another-mechanism, @sec:the-measurement-that-decides, @sec:criticism-across-scales và @sec:criticism-wrong-ideas.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy và giữ tờ giấy lại.

1. Mô hình đồng hồ cho đúng ba số trung bình của dữ liệu. Hãy nêu hai thứ khác mà bạn muốn xem ở 11 040 tế bào trước khi tin nó.
2. Do ngẫu nhiên, một tế bào sinh ra dài 3,3 µm, trong khi trung bình là 2,1 µm. Con của nó sẽ dài bao nhiêu lúc mới sinh, và con của con nó thì sao? Hãy viết ba con số cho tế bào chạy đồng hồ, ba con số cho tế bào phân chia ở một chiều dài cố định, và ba con số cho điều bạn nghĩ một tế bào thật sẽ làm.

@sec:residuals-with-a-pattern trả lời câu thứ nhất, và @sec:a-rival-with-another-mechanism trả lời câu thứ hai.
