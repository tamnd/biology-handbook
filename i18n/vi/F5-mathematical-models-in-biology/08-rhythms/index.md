---
title: Nhịp điệu
source: content/F5-mathematical-models-in-biology/08-rhythms/index.md
source_hash: "ddbba49c"
translator: agent:f5-ch08
reviewed_by: ""
---

::: figure fig:f5-08-opening-plate {fig=f5-08-opening-plate width=1 alt="Bên trái là một ống nhựa nhỏ đáy nhọn, nắp đậy kín, nửa dưới có chất lỏng trong. Những vòng sáu phần trong đó là KaiC. Bên phải một đường sóng êm lên rồi xuống ba lần trong 72 giờ, mỗi ngày có một đỉnh."}
Một cái ống với ba protein, và ba ngày nhịp điệu của nó. Đây là hình vẽ điều đã tìm thấy, không phải số đo. Các vòng sáu phần là protein KaiC, được vẽ to hơn rất nhiều.
:::

Năm 2005 Masato Nakajima và cộng sự cho ba protein của một loài vi khuẩn lam vào một cái ống nhỏ, cùng với nước, muối và ATP. Trong ống không có tế bào, không có gene, cũng không có ánh sáng bật rồi tắt. Sau đó cứ một lúc họ lại lấy ra một ít và xem một trong ba protein, KaiC, có bao nhiêu phần mang phosphate.

Tỉ lệ ấy tăng, rồi giảm, rồi lại tăng. Một vòng mất khoảng một ngày, và nó cứ thế đi tiếp ít nhất ba ngày [@nakajima2005; @vandervlist2025]. Cái ống giữ được giờ. Không ai đứng bên cạnh gõ nhịp cho nó.

Muốn dao động thì phải có một cú đẩy đúng lúc, mà ở đây không có gì đẩy cả. Câu đố ấy cũng có trong một cái lồng ruồi: số ruồi lên rồi xuống cứ năm sáu tuần một lần, dù thức ăn ngày nào cũng như nhau. Vậy câu hỏi của chương này là: một hệ giữ nhịp thế nào khi bên ngoài không có gì gõ nhịp cho nó?

Câu trả lời có hai phần, và bạn biết cả hai từ cái vòi sen. Một thứ bị chính lượng của nó kìm lại, và sự kìm lại ấy đến trễ.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao một phản ứng đến trễ có thể biến sự cân bằng thành dao động;
- viết phương trình tăng trưởng của một quần thể có độ trễ, và tìm khi nào nó dao động, với chu kì bao nhiêu;
- đọc số đếm của một lồng ruồi bên cạnh đường của một mô hình, và nói mô hình giải thích gì, bỏ qua gì;
- phân biệt chu trình giới hạn với những vòng kín khác trong mặt phẳng pha;
- giải thích ba gene, hoặc ba protein trong một cái ống, tạo ra độ trễ từ nhiều bước nhỏ như thế nào;
- nêu tên những điều mà một chu kì khớp tốt không chứng minh được.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được câu nào, hãy đọc lại chỗ được nêu tên sau câu hỏi đó.

::: check chk:f5-08-ready
1. $\frac{dN}{dt} = 5$ con ruồi mỗi ngày nói gì về một cái lồng ở thời điểm đó? (Chương 3, Tốc độ thay đổi.)
2. Trong phương trình logistic, tốc độ tăng là bao nhiêu khi $N = K$, và khi $N$ lớn hơn $K$? (Chương 4, Giới hạn của tăng trưởng.)
3. Một điểm của mặt phẳng pha chỉ điều gì, và một đường đi trong đó cho thấy gì? (Chương 5, Đường pha và mặt phẳng pha.)
4. Con số $n$ trong đường cong Hill làm thay đổi gì ở dạng của nó? (Chương 6, Liên kết và enzyme.)
5. Đạo hàm của $\cos t$ và của $\sin t$ là gì? (Giáo trình giải tích đầu tiên.)
:::

## Bản đồ của chương

@fig:f5-08-chapter-map cho thấy lối đi. Hai chặng đầu tìm nguyên nhân của dao động, và chặng thứ ba thử nó trên động vật. Ba chặng tiếp theo đi từ một vòng bất kì tới một vòng duy nhất, rồi vào trong tế bào.

::: figure fig:f5-08-chapter-map {fig=f5-08-chapter-map width=0.9 alt="Một lối đi có tám chặng xếp thành hai hàng, mỗi chặng có một hình nhỏ: một vòi sen, một đường cong dao động, một con ruồi, một vòng kín, ba vòng tròn nối thành vòng, một ống nhỏ, ba đường sóng dài ngắn khác nhau, và một tam giác cảnh báo."}
Tám chặng, theo thứ tự bạn gặp: @sec:a-shower-that-answers-late, @sec:a-late-brake-on-growth, @sec:blowflies-in-a-cage, @sec:a-loop-that-draws-itself, @sec:three-genes-in-a-ring, @sec:a-clock-in-a-tube, @sec:rhythms-across-scales và @sec:rhythms-wrong-ideas.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy và giữ tờ giấy lại.

1. Một lồng ruồi được một miếng gan nhỏ như nhau mỗi ngày, trong suốt một năm. Ruồi con cần khoảng hai tuần để lớn. Hãy vẽ số ruồi theo điều bạn chờ đợi.
2. Số ruồi quả thật có lên xuống. Bây giờ giả sử con non chỉ cần một tuần thay vì hai. Dao động sẽ nhanh hơn, nhỏ đi, hay dừng lại?

@sec:blowflies-in-a-cage trả lời cả hai câu.
