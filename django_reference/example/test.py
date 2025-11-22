kernel_size = [1, 2, 3]
stride = [1, 2]
padding = [0, 1]

for k in kernel_size:
    for s in stride:
        for p in padding:
            conv = nn.Conv2d(in_channels=3, out_channels=16, kernel_size=k, stride=s, padding=p)
            input_tensor = torch.randn(1, 3, 32, 32)
            output_tensor = conv(input_tensor)
            print(f'Kernel Size: {k}, Stride: {s}, Padding: {p} => Output Shape: {output_tensor.shape}')git filter-branch --index-filter 'git rm -r --cached --ignore-unmatch <file/dir>' HEAD

